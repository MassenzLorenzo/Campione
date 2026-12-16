# Architettura del prototipo

## Componenti

```
Browser
  │
  ▼
apps/web  (Next.js su Vercel, UE)
  │  REST + OpenAPI, polling dello stato delle run
  ▼
apps/api  (FastAPI su un VPS Aruba, dietro Caddy: ADR 0008)
  ├── routers/      un modulo per step: prodotto, target, pricing, compreresti, margini, review, persone_vere, vendite
  ├── motore/       logica pura e testabile, senza HTTP né database
  │     ├── profili.py      panel italiano da Istat (DAT-01)
  │     ├── compreresti.py  commento scritto → voto → sì/forse/no (MOT-02)
  │     ├── prezzo.py       intenzione a più prezzi, fascia per segmento (MOT-05)
  │     ├── affidabilita.py intervalli e indice (MOT-04, VAL-03)
  │     └── margini.py      calcoli economici e scenari (S5-01)
  ├── llm/          unico punto di contatto con i modelli: provider, cache, costi (MOT-01)
  ├── jobs/         tabella dei job e worker in background (MOT-03)
  └── db/           modelli SQLAlchemy e migrazioni Alembic
  │
  ▼
Postgres (UE)          Provider LLM + embedding (via llm/)
```

## Regole che tengono in piedi il resto
1. **Il motore non conosce il web.** `motore/` riceve dati e restituisce dati. Si prova da CLI e con test, senza avviare niente.
2. **Ogni chiamata ai modelli passa da `llm/`.** Così si cambia provider con una variabile e si sa sempre quanto costa una run.
3. **Le run sono asincrone.** L'API crea un job e risponde subito; il frontend chiede lo stato ogni 2 secondi.
4. **Riproducibilità.** Ogni run salva seed, versione del prompt, modello usato e costo. Stesso input + stesso seed = stesso risultato.
5. **Ogni numero mostrato ha il suo margine.** Nessuna percentuale arriva al frontend senza intervallo e indice di affidabilità.

## Dati principali

| Tabella | Contiene |
|---|---|
| `test` | un percorso 1–8 di un utente, step corrente, prezzo scelto |
| `prodotto` | scheda dello step 1 |
| `target` | segmenti dello step 2 |
| `run_simulazione` | tipo (compreresti, prezzo), stato, seed, modello, versione prompt, costo |
| `risposta_simulata` | profilo, commento, distribuzione 1–5, classe |
| `risultato` | aggregati per run e segmento, con intervalli |
| `scenario` | variante di un test con parametri cambiati (step 7) |
| `risposta_reale` | righe importate da CSV (step 6), usate per la calibrazione |
| `vendita_reale` | vendite inserite dopo il lancio (step 8) |

### Schema nel database (INF-03)
Modelli in `apps/api/db/models.py`, migrazioni Alembic in `apps/api/db/migrations/versions/`. `risposta_reale` e `vendita_reale` non esistono ancora: le aggiungono S6-01 e S8-01 con una migrazione nuova.

Regole comuni: chiave `id` UUID, `created_at` e `updated_at` su ogni tabella, chiavi esterne con `ON DELETE CASCADE` verso `test` o `run_simulazione` (cancellare un test cancella tutto il resto). Tipi e stati sono testo con un vincolo `CHECK` sui valori ammessi, non enum di Postgres, così si cambiano con una migrazione semplice.

| Tabella | Colonne principali | Vincoli |
|---|---|---|
| `test` | `nome`, `step_corrente`, `prezzo_scelto` | `step_corrente` tra 1 e 8 |
| `prodotto` | `test_id`, `nome`, `categoria`, `descrizione`, `confezione`, `prezzo_indicativo`, `canale_vendita`, `immagine_url` | uno per test; prezzo > 0; `categoria`: food, beauty, altro (S1-01) |
| `target` | `test_id`, `filtri` (JSON: `fasce_eta`, `sessi`, `ripartizioni`, `quinti_reddito`, liste vuote = tutti; S2-01), `n_profili` (clienti simulati del test: sempre 200, presi dentro il target con le proporzioni Istat, `motore/target.py`) | uno per test; `n_profili` > 0 |
| `run_simulazione` | `test_id`, `tipo`, `stato`, `avanzamento`, `profili_falliti`, `seed`, `modello`, `versione_prompt`, `costo_eur`, `errore` | `tipo`: compreresti, prezzo; `stato`: in_coda, in_corso, completata, fallita; `avanzamento` tra 0 e 100 |
| `risposta_simulata` | `run_id`, `profilo` (JSON, sintetico), `segmento`, `prezzo`, `commento`, `distribuzione` (5 valori), `classe` | `classe`: si, forse, no |
| `risultato` | `run_id`, `segmento`, `prezzo`, `classe`, `quota`, `intervallo_basso`, `intervallo_alto`, `affidabilita`, `n_risposte` | `intervallo_basso ≤ quota ≤ intervallo_alto`, tutto tra 0 e 1; una riga per run, segmento, prezzo e classe |
| `scenario` | `test_id`, `test_variante_id`, `nome`, `parametri` (JSON) | la variante resta se si cancella, il legame diventa vuoto |

Quote e intervalli sono frazioni tra 0 e 1; i prezzi sono in euro con due decimali. `prezzo` è vuoto nelle run "Lo compreresti?" e pieno nelle run di pricing.

Per cambiare lo schema: modifica `db/models.py`, poi `uv run alembic revision --autogenerate -m "cosa cambia"`, rileggi la migrazione generata e lancia `uv run alembic upgrade head`. Il test `test_models_match_migrations` fallisce se un modello cambia senza migrazione. Le migrazioni già in `main` non si modificano.

## Simulazioni in background (MOT-03)
La tabella `run_simulazione` fa da coda; non ci sono code esterne.
- Un endpoint mette la run in coda con `jobs.coda.crea_run`, fa il commit e risponde subito con l'id (regola 3).
- Il worker (`jobs/worker.py`) parte con l'API: `JOBS_CONCORRENZA` cicli prendono le run `in_coda` (`FOR UPDATE SKIP LOCKED`, quindi mai due volte la stessa) e le eseguono in un thread.
- Ogni tipo di run ha un esecutore (`jobs/esecutore.py`, registro `ESECUTORI`) in tre parti: `prepara` legge dal database e restituisce i lavori (uno per profilo e ripetizione), `esegui` fa un lavoro senza database, `concludi` salva i risultati. Un lavoro che fallisce viene contato in `profili_falliti` e saltato; se riesce meno di metà dei lavori la run fallisce.
- L'avanzamento si salva dopo ogni lavoro e arriva a 100 solo quando i risultati sono salvati. Il frontend lo legge con `GET /run/{id}` ogni 2 secondi.
- Al riavvio le run rimaste `in_corso` diventano `fallita` con un messaggio che chiede di rilanciarle; anche fermando l'API la run in corso si interrompe al lavoro successivo. Questo presuppone una sola istanza dell'API, come nel deploy del prototipo.

## Contratto API
Il contratto tra `apps/api` e `apps/web` sono gli schemi Pydantic in `apps/api/schemas/` (CTR-01). Da lì escono l'OpenAPI e i tipi TypeScript, così frontend e backend lavorano in parallelo.

```
apps/api/schemas/*.py ──► apps/web/lib/api/openapi.json ──► apps/web/lib/api/schema.d.ts
                                                              ├── lib/api/tipi.ts        nomi brevi
                                                              └── lib/api/dati-finti.ts  dati finti per ogni step
```

- Gli endpoint che non esistono ancora rispondono **501** e dicono quale issue li implementa. Una UI si sviluppa con `lib/api/dati-finti.ts`, senza avviare l'API.
- Ogni percentuale è un `Percentuale`: valore da 0 a 100, intervallo e affidabilità. Pydantic rifiuta quelle senza intervallo o con il valore fuori dall'intervallo.
- **Quando cambi uno schema**, nella stessa PR:
  1. `cd apps/api && uv run python -m scripts.esporta_openapi`
  2. `cd apps/web && npm run tipi:api`
  3. `npx tsc --noEmit` e aggiorna i dati finti che segnala.

  Se salti il passo 1 fallisce un test di pytest; se salti il 2 fallisce la CI del web.
- Il database salva quote e intervalli come frazioni tra 0 e 1, l'API li espone da 0 a 100: la conversione la fa l'endpoint. Gli stati della run sono gli stessi del database.
- I file `openapi.json` e `schema.d.ts` sono generati: non si modificano a mano.

## Cosa resta fuori dal prototipo
- Collegamento a Shopify, WooCommerce o Amazon (modalità "con storico").
- Interviste automatiche su Prolific: nel prototipo le risposte vere si importano da CSV.
- Crediti e pagamenti.
- Dataset Amazon Reviews e Open Food Facts, finché non è chiarita la licenza (DAT-02).
