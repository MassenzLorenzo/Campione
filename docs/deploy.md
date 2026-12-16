# Deploy di anteprima (INF-04)

Tre pezzi, tutti senza costi:

| Parte | Dove | Indirizzo | Si aggiorna |
|---|---|---|---|
| Sito (`apps/web`) | Vercel, funzioni a Francoforte (`fra1`) | fisso per `main`, uno nuovo per ogni PR | a ogni push |
| API (`apps/api`) | VPS di Lorenzo su Aruba Cloud, dietro Caddy (ADR 0008) | `https://campione-api.lorenzomassenz.com` | dopo ogni CI verde su `main` |
| Database | Neon, Francoforte (ADR 0005) | in `DATABASE_URL` | con le migrazioni all'avvio dell'API |

Le anteprime delle PR usano tutte l'API e il database di `main`: un'API separata per ogni PR non c'è. Le anteprime sono aperte a chi ha il link: il prototipo non contiene dati veri.

Niente segreti nel repo:
- gli indirizzi con password stanno solo in `/opt/campione/api.env` sul VPS, nelle variabili di Vercel e in `apps/api/.env`, che git ignora;
- la chiave di deploy sta solo nei segreti del repo su GitHub.

## Come si aggiorna l'API

1. Una PR viene unita in `main` e la CI passa.
2. Il workflow **Deploy API** (`.github/workflows/deploy-api.yml`):
   - costruisce l'immagine di `apps/api/Dockerfile`, la stessa che la CI prova su un database vuoto;
   - la pubblica come `ghcr.io/massenzlorenzo/campione-api:<commit>`;
   - entra sul VPS come `campione-deploy`. La chiave può fare una cosa sola: lanciare `/opt/campione/aggiorna.sh <commit>`.
3. `aggiorna.sh`:
   - scarica l'immagine e la avvia; all'avvio l'API applica le migrazioni;
   - controlla `/health`. Se l'API non risponde entro 90 secondi, stampa i log e rimette il commit di prima.
4. Il workflow controlla anche `https://campione-api.lorenzomassenz.com/health` da fuori.

Per rilanciare un deploy a mano: **Actions → Deploy API → Run workflow** su `main`.

## API sul VPS (una volta sola)

### 1. DNS (Lorenzo)

Dove si gestisce il DNS di `lorenzomassenz.com`:
- record **A** `campione-api` → l'IPv4 del VPS;
- se c'è anche IPv6, record **AAAA** `campione-api` → l'IPv6 del VPS.

Controllo dal proprio computer: `nslookup campione-api.lorenzomassenz.com` deve rispondere con l'IP del VPS.

### 2. Cartella e utente di deploy (Lorenzo, in SSH come root)

```bash
# Utente senza password, che può usare Docker. La sua cartella è /opt/campione.
useradd --system --create-home --home-dir /opt/campione --shell /bin/sh --groups docker campione-deploy
usermod -p "*" campione-deploy   # niente password, ma account non bloccato: serve per entrare con la chiave
cd /opt/campione

# I due file del repo
curl -fsSLo compose.yml https://raw.githubusercontent.com/MassenzLorenzo/Campione/main/deploy/vps/compose.yml
curl -fsSLo aggiorna.sh https://raw.githubusercontent.com/MassenzLorenzo/Campione/main/deploy/vps/aggiorna.sh
chmod 755 aggiorna.sh

# Rete di Caddy (vedi `docker inspect infrastruttura-caddy-1`)
echo 'CADDY_NETWORK=infrastruttura_default' > .env

# Segreti dell'API: l'indirizzo di Neon *senza* "pooler", lo stesso di NEON_DATABASE_URL in apps/api/.env
nano api.env
#   DATABASE_URL=postgresql://...?sslmode=require
chmod 600 api.env
chown -R campione-deploy:campione-deploy /opt/campione
```

`CORS_ORIGINS` e `CORS_ORIGIN_REGEX` non servono: il sito chiama l'API dal suo server, non dal browser.

### 3. Chiave di deploy (Claude genera la chiave, Lorenzo incolla la parte pubblica)

Claude genera una coppia di chiavi solo per il deploy. Mette la chiave privata nei segreti del repo e dà a Lorenzo la riga pubblica, che va scritta così:

```bash
install -d -m 700 -o campione-deploy -g campione-deploy /opt/campione/.ssh
echo 'command="/opt/campione/aggiorna.sh",restrict ssh-ed25519 AAAA... campione-deploy' > /opt/campione/.ssh/authorized_keys
chown campione-deploy:campione-deploy /opt/campione/.ssh/authorized_keys
chmod 600 /opt/campione/.ssh/authorized_keys
```

`command=` fa sì che con questa chiave l'unica cosa possibile sia lanciare lo script; `restrict` toglie terminale, inoltro di porte e tutto il resto.

Segreti del repo (**Settings → Secrets and variables → Actions**):

| Nome | Tipo | Valore |
|---|---|---|
| `VPS_HOST` | segreto | `campione-api.lorenzomassenz.com` |
| `VPS_USER` | segreto | `campione-deploy` |
| `VPS_SSH_KEY` | segreto | la chiave privata di deploy |
| `VPS_KNOWN_HOSTS` | segreto | l'impronta del server, da `ssh-keyscan campione-api.lorenzomassenz.com` |
| `VPS_PORT` | segreto, facoltativo | la porta SSH, se non è 22 |
| `API_URL` | variabile | `https://campione-api.lorenzomassenz.com` |

Finché `VPS_HOST` o `VPS_SSH_KEY` mancano, il workflow pubblica l'immagine e salta il deploy senza errori.

### 4. Caddy (Lorenzo, in SSH)

Il Caddyfile è montato come file singolo nel container. Va **aggiunto in fondo** senza sostituirlo: un editor che salva un file nuovo cambierebbe il file sul disco, e il container continuerebbe a vedere quello vecchio.

```bash
curl -fsSL https://raw.githubusercontent.com/MassenzLorenzo/Campione/main/deploy/vps/Caddyfile.campione >> /root/infrastruttura/Caddyfile
docker exec infrastruttura-caddy-1 caddy reload --config /etc/caddy/Caddyfile
```

Caddy chiede da solo il certificato HTTPS appena il DNS del punto 1 punta al server.

### 5. Primo deploy

1. **Actions → Deploy API → Run workflow** su `main`: pubblica l'immagine.
2. Al primo caricamento il pacchetto è privato. Lorenzo lo rende pubblico **una volta**: profilo GitHub → **Packages → campione-api → Package settings → Change visibility → Public**. Nell'immagine non ci sono segreti (`apps/api/.dockerignore` esclude `.env`).
3. Se il deploy era fallito perché il pacchetto era privato, si rilancia il workflow.
4. Controllo: `https://campione-api.lorenzomassenz.com/health` risponde `{"status":"ok"}` e `/docs` mostra la documentazione.

Comandi utili sul VPS:

```bash
cd /opt/campione
docker compose ps                    # stato e controllo di salute
docker compose logs --tail 100 api   # log
cat .env                             # API_TAG = commit in produzione
sudo -u campione-deploy ./aggiorna.sh <commit>   # deploy a mano di un commit già pubblicato
```

## Sito su Vercel

Già fatto da Claude il 16 dicembre 2026 sul progetto `campione`: cartella `apps/web`, framework Next.js, funzioni a Francoforte, anteprime senza login. Restano due passi:

1. **Collegare il repo** (Lorenzo): progetto `campione` → **Settings → Git → Connect Git Repository** → `MassenzLorenzo/Campione`. Da quel momento ogni push su `main` va in produzione e ogni PR riceve un link di anteprima, che Vercel scrive anche nella PR.
2. **Variabile `API_URL`** (Production e Preview) = `https://campione-api.lorenzomassenz.com`, senza `/` finale. Dopo averla aggiunta serve un nuovo deploy (**Deployments → Redeploy**).

Le variabili `STORAGE_*` aggiunte dall'integrazione Neon non servono al sito: il database lo usa solo l'API.

## Controllo finale

- Apri l'indirizzo di produzione del sito: la home deve dire che l'API è raggiungibile.
- Apri una PR qualsiasi: nei check compare il link di anteprima di Vercel, e la sua home dice la stessa cosa.
- Nella CI, il job **api** costruisce la stessa immagine del VPS, controlla che parta su un database vuoto e controlla i file di `deploy/vps`.

## Se qualcosa non va

| Sintomo | Dove guardare |
|---|---|
| La home dice "API non raggiungibile" | `API_URL` su Vercel (senza `/` finale, poi Redeploy) e `https://campione-api.lorenzomassenz.com/health` |
| Deploy API: `Permission denied (publickey)` | `/opt/campione/.ssh/authorized_keys`: proprietario `campione-deploy`, permessi 600, cartella 700. Se `sshd_config` ha `AllowUsers`, aggiungere `campione-deploy` |
| Deploy API: `Host key verification failed` | il segreto `VPS_KNOWN_HOSTS` non corrisponde al server: rifare `ssh-keyscan` |
| Deploy API: `denied` o `unauthorized` al pull dell'immagine | il pacchetto `campione-api` è ancora privato (punto 5) |
| Deploy API: l'API non risponde su `/health` | i log li stampa il workflow: di solito `DATABASE_URL` mancante o sbagliata in `api.env`. Lo script è già tornato al commit di prima |
| `https://campione-api...` non risponde, ma `docker compose ps` dice `healthy` | Caddy: il blocco è nel Caddyfile? Il DNS punta al VPS? Log con `docker logs infrastruttura-caddy-1` |
| Errore SSL verso il database | l'indirizzo di Neon deve tenere `?sslmode=require` |
| L'anteprima chiede un login Vercel | Settings → Deployment Protection: Vercel Authentication spenta |
