# Deploy di anteprima (INF-04)

Due servizi, entrambi in UE:

| Parte | Dove | Indirizzo | Si aggiorna |
|---|---|---|---|
| Sito (`apps/web`) | Vercel, funzioni a Francoforte (`fra1`) | fisso per `main`, uno nuovo per ogni PR | a ogni push |
| API (`apps/api`) | Railway, regione UE | fisso | a ogni push su `main` |
| Database | Neon, Francoforte (ADR 0005) | in `DATABASE_URL` | con le migrazioni all'avvio dell'API |

Le anteprime delle PR usano tutte l'API e il database di `main`: un'API separata per ogni PR non c'è ancora (proposta di issue nella PR di INF-04). Le anteprime sono aperte a chi ha il link: il prototipo non contiene dati veri.

Niente segreti nel repo: gli indirizzi con password stanno solo nelle variabili di Vercel e Railway e in `apps/api/.env`, che git ignora.

## API su Railway (una volta sola, Lorenzo)

Nel repo c'è già tutto quello che serve al build: `apps/api/Dockerfile` e `apps/api/railway.json` (controllo su `/health`, riavvio se si blocca).

1. Su [railway.com](https://railway.com): **New Project → Deploy from GitHub repo** → `MassenzLorenzo/Campione`. Se Railway chiede l'accesso a GitHub, dagli accesso solo a questo repo.
2. Apri il servizio creato → **Settings**:
   - **Source → Root Directory**: `apps/api`
   - **Config-as-code → Railway Config File**: `/apps/api/railway.json`. Il percorso parte dalla radice del repo: con una Root Directory impostata Railway non lo trova da solo.
   - **Deploy → Regions**: una regione in Europa (per esempio quella di Amsterdam). Va scelta prima di caricare dati.
   - **Networking → Generate Domain**: crea l'indirizzo pubblico, del tipo `https://<nome>.up.railway.app`.
3. **Variables** del servizio:
   - `DATABASE_URL` = l'indirizzo di Neon, lo stesso di `NEON_DATABASE_URL` in `apps/api/.env` (quello *senza* "pooler").
   - `CORS_ORIGINS` e `CORS_ORIGIN_REGEX`: lasciale vuote. Il sito chiama l'API dal suo server, non dal browser: servono solo se un giorno lo farà.
4. Railway costruisce l'immagine e la avvia. Ai log devono comparire le migrazioni (`Running upgrade ... -> 0002`, o niente se il database è già aggiornato) e `Uvicorn running`. Se le migrazioni falliscono, l'API non parte e resta online la versione di prima.
5. Controllo: `https://<nome>.up.railway.app/health` risponde `{"status":"ok"}` e `/docs` mostra la documentazione.

## Sito su Vercel

Già fatto da Claude il 16 dicembre 2026 sul progetto `campione`: cartella `apps/web`, framework Next.js, funzioni a Francoforte, anteprime senza login. Restano due passi:

1. **Collegare il repo** (Lorenzo): progetto `campione` → **Settings → Git → Connect Git Repository** → `MassenzLorenzo/Campione`. Da quel momento ogni push su `main` va in produzione e ogni PR riceve un link di anteprima, che Vercel scrive anche nella PR.
2. **Variabile `API_URL`** (Production e Preview) = l'indirizzo di Railway del punto 2, senza `/` finale. Dopo averla aggiunta serve un nuovo deploy (**Deployments → Redeploy**).

Le variabili `STORAGE_*` aggiunte dall'integrazione Neon non servono al sito: il database lo usa solo l'API.

## Controllo finale

- Apri l'indirizzo di produzione del sito: la home deve dire che l'API è raggiungibile.
- Apri una PR qualsiasi: nei check compare il link di anteprima di Vercel, e la sua home dice la stessa cosa.
- Nella CI, il job **api** costruisce la stessa immagine di Railway e controlla che parta su un database vuoto.

## Se qualcosa non va

| Sintomo | Dove guardare |
|---|---|
| La home dice "API non raggiungibile" | `API_URL` su Vercel (senza `/` finale, poi Redeploy) e `/health` di Railway |
| Railway: deploy fallito al controllo di salute | log del deploy: di solito `DATABASE_URL` mancante o sbagliata |
| Errore SSL verso il database | l'indirizzo di Neon deve tenere `?sslmode=require` |
| L'anteprima chiede un login Vercel | Settings → Deployment Protection: Vercel Authentication spenta |
