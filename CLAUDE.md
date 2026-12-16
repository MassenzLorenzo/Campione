# Campione · istruzioni per Claude Code

Campione è un simulatore di clienti con l'AI: aiuta brand e negozi italiani a capire se un prodotto nuovo venderà, a quale prezzo e con quale margine, prima di produrlo. Stiamo costruendo il **prototipo** (4 sprint). Tutto il codice è scritto con Claude Code e rivisto da Lorenzo prima del merge.

## Da leggere prima di lavorare
- `docs/contesto-progetto.md`: prodotto, mercato, limiti dei clienti simulati.
- `docs/flusso-utente.md`: gli 8 step dell'app e le schede di riferimento (B1, B2, C5, C6, D6, D7, B7, C11). I disegni delle schede sono in `docs/flusso-utente.pdf`.
- `docs/architettura.md`: componenti, regole, tabelle.
- `docs/decisions/`: decisioni già prese (ADR). Non contraddirle senza dirlo nella PR.
- La issue su cui lavori: `gh issue view <numero>`.

## Stack
- `apps/web`: Next.js (App Router), TypeScript, Tailwind, shadcn/ui, Recharts. Gestore pacchetti npm.
- `apps/api`: FastAPI, Python 3.12, uv, SQLAlchemy 2 + Alembic, Pydantic v2, pytest, ruff, mypy.
- Postgres 16 in locale con `docker compose up -d`.

## Regole dell'architettura
1. `apps/api/motore/` è logica pura: niente FastAPI, niente database, niente rete se non tramite `llm/`. Si prova da CLI e con test.
2. Ogni chiamata a un modello passa da `apps/api/llm/`. Mai chiamare un SDK di provider da altri punti.
3. Le simulazioni sono job in background (`apps/api/jobs/`): un endpoint crea la run e risponde subito.
4. Ogni run salva seed, modello, versione del prompt e costo. Stesso input + stesso seed = stesso risultato.
5. Ogni percentuale mostrata all'utente ha un intervallo e un indice di affidabilità.
6. I clienti simulati sono più ottimisti delle persone vere e esagerano le differenze tra segmenti: l'interfaccia lo dice sempre.

## Convenzioni
- Testi dell'interfaccia e messaggi d'errore in italiano, tono semplice, niente gergo.
- Nomi di dominio in italiano come in `docs/architettura.md` (prodotto, target, motore, compreresti, margini); il resto del codice in inglese.
- Funzioni piccole, tipi espliciti, nessun `any` in TypeScript, nessun `# type: ignore` senza commento.
- Le migrazioni Alembic già unite in `main` non si modificano: se ne crea una nuova.

## Come lavori su una issue
1. Leggi la issue e i file citati. Controlla che le dipendenze siano chiuse; se una non lo è, dimmelo prima di iniziare.
2. Mostra un piano breve (file da toccare, test da scrivere) e **aspetta l'ok**.
3. Lavora sul branch indicato nella issue, partendo da `main` aggiornato.
4. Resta nel perimetro della issue. Quello che trovi in più va nella PR come proposta di nuova issue.
5. Scrivi i test insieme al codice. Il motore e i calcoli hanno sempre test.
6. Prima di aprire la PR esegui `/prepara-review`.

## Comandi
```bash
# database (Postgres 16 locale)
docker compose up -d
# api (prima volta: cp apps/api/.env.example apps/api/.env)
cd apps/api && uv sync && uv run uvicorn main:app --reload
cd apps/api && uv run ruff check . && uv run ruff format --check . && uv run mypy . && uv run pytest
# web (prima volta: cp apps/web/.env.example apps/web/.env.local)
cd apps/web && npm ci && npm run dev
cd apps/web && npm run lint && npx tsc --noEmit && npm test && npm run build
# contratto API, dopo aver cambiato uno schema in apps/api/schemas (vedi docs/architettura.md)
cd apps/api && uv run python -m scripts.esporta_openapi && cd ../web && npm run tipi:api
```
Validi da INF-01. Le migrazioni (`cd apps/api && uv run alembic upgrade head`) da INF-03, la CI (`.github/workflows/ci.yml`) da INF-02. I test del database usano il Postgres di `docker compose` (database `campione_test`): se è spento vengono saltati in locale, nella CI falliscono. Se un comando non esiste ancora, non inventarlo, dillo.

## Cose da non fare mai
- Committare segreti, chiavi API o file `.env`. Solo `.env.example`.
- Chiamare un modello vero nei test: si usa il FakeProvider.
- Disattivare test, regole di lint o controlli della CI per far passare una PR.
- Aggiungere dipendenze senza spiegare nella PR perché servono.
- Salvare dati personali reali (nomi, email) di consumatori o clienti.
- Inventare numeri, fonti o dati Istat: se un dato manca, scrivilo.
