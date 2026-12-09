# Architettura del prototipo

## Componenti

```
Browser
  │
  ▼
apps/web  (Next.js su Vercel, UE)
  │  REST + OpenAPI, polling dello stato delle run
  ▼
apps/api  (FastAPI su Railway, UE)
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

## Cosa resta fuori dal prototipo
- Collegamento a Shopify, WooCommerce o Amazon (modalità "con storico").
- Interviste automatiche su Prolific: nel prototipo le risposte vere si importano da CSV.
- Crediti e pagamenti.
- Dataset Amazon Reviews e Open Food Facts, finché non è chiarita la licenza (DAT-02).
