# Campione

Simulatore di clienti con l'AI: aiuta brand food e beauty italiani a capire se un prodotto nuovo venderà, a quale prezzo e con quale margine, prima di produrlo. Questo repo contiene il **prototipo**, sviluppato con Claude Code in 4 sprint.

- Contesto del prodotto: `docs/contesto-progetto.md`
- Flusso in 8 step: `docs/flusso-utente.md`
- Architettura: `docs/architettura.md`
- Decisioni prese: `docs/decisions/`
- Deploy di anteprima (Vercel + Railway + Neon): `docs/deploy.md`
- Come lavoriamo: `CONTRIBUTING.md`
- Istruzioni per Claude Code: `CLAUDE.md`

## Avvio in locale

### Cosa serve sul computer
- [Git](https://git-scm.com)
- [Node.js](https://nodejs.org) 22 o successivo (con npm)
- [uv](https://docs.astral.sh/uv/getting-started/installation/): installa da solo Python 3.12, non serve averlo già
- [Docker Desktop](https://www.docker.com/products/docker-desktop/), acceso, per il database

### Struttura
```
apps/web   interfaccia, Next.js + TypeScript         → http://localhost:3000
apps/api   API e motore, FastAPI + Python 3.12        → http://localhost:8000
docs/      contesto, flusso, architettura, decisioni
```

### Primo avvio (tre terminali, dalla radice del repo)
I comandi funzionano in Git Bash, nel terminale di macOS e Linux e in PowerShell.

**1. Database**
```bash
docker compose up -d                     # Postgres 16 su localhost:5432
docker compose ps                        # lo stato deve diventare "healthy"
```

**2. API**
```bash
cd apps/api
cp .env.example .env                     # in PowerShell: Copy-Item .env.example .env
uv sync
uv run alembic upgrade head              # crea o aggiorna le tabelle
uv run python -m db.seed                 # facoltativo: un test demo con prodotto e target
uv run uvicorn main:app --reload
```
Controlla che risponda: apri http://localhost:8000/health (deve mostrare `{"status":"ok"}`). La documentazione delle API è su http://localhost:8000/docs.

**3. Web**
```bash
cd apps/web
cp .env.example .env.local               # in PowerShell: Copy-Item .env.example .env.local
npm ci
npm run dev
```
Apri http://localhost:3000: la home dice se l'API è raggiungibile. La demo statica del percorso, con dati di esempio, è su http://localhost:3000/demo/step/1 e non ha bisogno dell'API.

### Controlli prima di una PR
La CI (`.github/workflows/ci.yml`) gira su ogni pull request e su ogni push su `main`, con due job: **api** e **web**. Se un controllo fallisce, la PR non si può unire (vale dopo che Lorenzo attiva la protezione di `main`, punto 7 più sotto). Per lanciare gli stessi controlli in locale, dalla radice del repo:
```bash
cd apps/api && uv sync --locked && uv run ruff check . && uv run ruff format --check . && uv run mypy . && uv run pytest
cd apps/web && npm ci && npm run lint && npx tsc --noEmit && npm test && npm run build
```
Se `ruff format --check` segnala dei file, `uv run ruff format .` li sistema da solo.

### Spegnere tutto
`Ctrl+C` nei terminali di api e web, poi `docker compose down` (i dati restano; `docker compose down -v` li cancella).

---

## Mettere il kit su GitHub (una volta sola)

### 0. Cosa serve sul computer
- `git` e la [GitHub CLI](https://cli.github.com) (`gh`)
- Python 3.9 o successivo (solo per lo script di setup)

### 1. Scegli dove vive il repo
La review obbligatoria di Lorenzo si impone proteggendo il branch `main`. Su GitHub gratuito questo funziona solo sui repo **pubblici**; sui privati serve un piano a pagamento.

| Opzione | Protezione di `main` | Note |
|---|---|---|
| Repo privato sull'account personale di Lorenzo con GitHub Pro | Sì | GitHub Pro è incluso nel GitHub Student Developer Pack, se si è idonei. I membri del team si invitano come collaboratori |
| Repo pubblico in un'organizzazione gratuita | Sì | Codice e task visibili a chiunque |
| Repo privato in un'organizzazione gratuita | No | La review di Lorenzo resta una regola di squadra, non un blocco tecnico |

### 2. Collega la GitHub CLI al tuo account
```bash
gh auth login                            # scegli GitHub.com, HTTPS, accesso dal browser
gh auth refresh -s project               # permesso per creare il Project
```

### 3. Metti il tuo utente in CODEOWNERS
Scompatta lo zip e apri `.github/CODEOWNERS` con un editor di testo. Sostituisci `@SOSTITUISCI-CON-IL-TUO-UTENTE` con il tuo nome utente GitHub, preceduto da `@`.

Le cartelle `.github` e `.claude` iniziano con un punto e il Finder o Esplora risorse le nasconde. Per vederle: `ls -a` nel terminale, oppure `Cmd + Shift + .` nel Finder.

### 4. Crea il repo e carica i file, dal terminale
Non usare il caricamento dal browser: le cartelle che iniziano con il punto spesso non vengono caricate.

```bash
cd campione-kickoff                      # la cartella dello zip scompattato
git init -b main
git add .
git commit -m "Kit di avvio del prototipo"
gh repo create campione --private --source=. --push
```
Per un repo pubblico usa `--public`. Per crearlo in un'organizzazione scrivi `NOME-ORG/campione` al posto di `campione`. Su Windows, nei comandi seguenti usa `python` al posto di `python3`.

### 5. Crea issue, sprint e board
`PROPRIETARIO` è il tuo nome utente o il nome dell'organizzazione.
```bash
# prova: mostra cosa farebbe, senza toccare GitHub
python3 setup/setup_github.py --repo PROPRIETARIO/campione \
  --start 2026-12-14 --salta 2026-12-21,2026-12-28 --dry-run

# esecuzione vera (si può rilanciare senza creare doppioni)
python3 setup/setup_github.py --repo PROPRIETARIO/campione \
  --start 2026-12-14 --salta 2026-12-21,2026-12-28
```
Lo script crea etichette, 4 milestone (una per sprint), 38 issue con il prompt per Claude Code e il Project "Campione · Prototipo" con i campi Priorità, Dimensione, Sprint, Step e Area.

### 6. Completa il Project (2 minuti, a mano)
- Nel campo **Status** aggiungi le colonne `Pronta` e `In review`, così la board è: Todo → Pronta → In Progress → In review → Done.
- Crea tre viste: Board per Status filtrata sullo sprint corrente, Tabella raggruppata per Step, "Mie" filtrata su assegnatario.
- Sposta in `Pronta` le task dello sprint 1 senza dipendenze: INF-01, DES-01, RIC-01, VAL-01.

### 7. Proteggi `main` (se l'opzione scelta lo permette)
In **Settings → Branches → Add branch protection rule**, nome del branch `main`:
- Require a pull request before merging, con 1 approvazione
- Require review from Code Owners
- dopo che la issue INF-02 (CI) è unita: Require status checks to pass

In **Settings → General → Pull Requests** lascia attivo solo **Allow squash merging**.

### 8. Invita il team
**Settings → Collaborators** (o i membri dell'organizzazione) con permesso di scrittura. Ognuno poi:
```bash
gh repo clone PROPRIETARIO/campione
cd campione
claude                                   # avvia Claude Code nella radice del repo
/lavora-issue 1                          # numero della issue presa dalla colonna Pronta
```
