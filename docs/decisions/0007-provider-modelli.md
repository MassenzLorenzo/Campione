# 0007 · Provider dei modelli: API Claude di Anthropic, dietro il modulo `llm`

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo

## Contesto
MOT-01 (#7) crea `apps/api/llm/`, l'unico punto da cui il codice chiama i modelli (regola 2 di `docs/architettura.md`). Serve almeno un provider reale per la chat. Gli embedding sono già decisi: MiniLM in locale (ADR 0003).

Vincoli e dati già raccolti:
- **Budget.** DEC-01 (#38) chiede meno di 5 € di modelli per test. STR-01 (#41) stima 1,2 M token di input e 0,3 M di output per studio.
- **Dati in UE.** È un vincolo del progetto. DAT-03 (#63) elenca i requisiti per il fornitore: DPA, trattamento in UE o clausole standard, nessun allenamento sui dati, conservazione breve.
- **Cosa riporta STR-01** (fonti consultate il 16/12/2026):
  - l'API diretta di Anthropic non offre la residenza dei dati in UE; la via UE passa da Bedrock o Vertex;
  - OpenAI offre la residenza in UE su approvazione e con un sovrapprezzo;
  - entrambi conservano i dati fino a 30 giorni, salvo accordi di conservazione zero.

Il listino Anthropic, consultato il 16/12/2026 su [platform.claude.com/docs/en/about-claude/pricing](https://platform.claude.com/docs/en/about-claude/pricing), è riportato in `apps/api/llm/pricing.py`. Con le ipotesi di STR-01, il costo per studio di ogni modello è:

| Modello | Input / output (per 1 M token) | Costo per studio (stima) |
|---|---|---:|
| Claude Opus 5.5 | 4 $ / 20 $ | 10,80 $ |
| Claude Sonnet 5.5 | 2 $ / 10 $ | 5,40 $ |
| Claude Haiku 5.5 (prompt fino a 100.000 token) | 0,10 $ / 0,50 $ | 0,27 $ |

La stima va presa con cautela, in entrambe le direzioni. Su questi modelli il ragionamento è sempre attivo e i suoi token si pagano come output, quindi il costo vero può essere più alto. Un `effort` basso lo riduce. Va misurato con le prime run vere.

## Opzioni considerate
1. **API Claude di Anthropic.** Il team l'ha già valutata in STR-01. La scelta del modello si fa con una variabile e l'SDK è ufficiale. Con l'API diretta, però, l'inferenza non resta in UE.
2. **OpenAI.** Offre la residenza in UE su approvazione. Il modello economico valutato in STR-01 costa circa 3 volte Claude Haiku 5.5.
3. **Mistral.** È un'azienda europea, ma STR-01 non l'ha valutata: prezzi e condizioni sono da verificare.

## Decisione
Usiamo l'**API Claude di Anthropic**, con l'SDK ufficiale `anthropic`, solo dentro `apps/api/llm/providers/anthropic.py`. Il codice non dipende dal provider: per aggiungerne un altro basta un file in `llm/providers/` e un valore di `LLM_PROVIDER`.

- **Modello:** `LLM_MODEL`, di default `claude-opus-5-5`. Per stare sotto i 5 € per test si può passare a `claude-haiku-5-5` cambiando solo la variabile. Va deciso misurando la qualità dei commenti, non solo il costo.
- **Rifiuti:** `fallbacks="default"`. Se il modello rifiuta per motivi di policy, l'API riprova sul modello di riserva nella stessa chiamata. Il costo si calcola sul modello che ha risposto davvero.
- **Retry:** li fa il nostro client, uguali per ogni provider; l'SDK ha `max_retries=0`. Si ritentano solo gli errori temporanei: 408, 409, 429, 5xx, rete e timeout.
- **Riproducibilità:** l'API non ha un parametro `seed` e i modelli attuali non accettano `temperature`. "Stesso input + stesso seed = stesso risultato" (regola 4) è garantito dalla cache delle risposte. La chiave della cache è un hash di provider, modello, prompt e seed; con `LLM_CACHE_DIR` la cache vive su disco.
- **Default sicuro:** `LLM_PROVIDER=fake`. Senza configurazione nessuna chiamata va a un modello vero, e i test usano sempre il provider finto.

## Conseguenze
- **Il vincolo dei dati in UE non è rispettato** con l'API diretta: l'inferenza è globale. Per il prototipo con dati di prova è accettabile; prima della beta con dati di clienti va risolto, con le opzioni sotto. Il codice non cambia: cambiano solo client e configurazione.
  - Claude su Bedrock o su Vertex in regione UE, da verificare per i modelli che usiamo;
  - un altro provider con residenza in UE.
- **DAT-03 (#63):** le righe sul fornitore (DPA, conservazione, allenamento sui dati) vanno compilate per Anthropic e verificate sulle condizioni commerciali al momento dell'attivazione della chiave.
- **Costo per run:** ogni run salva `n_chiamate`, `token_input`, `token_output` e `costo_usd` (migrazione 0003). `costo_eur` si compila solo con un cambio impostato in `LLM_EUR_PER_USD`, con fonte e data: non inventiamo il cambio.
- **Il listino è scritto nel codice.** Quando Anthropic cambia i prezzi, va aggiornato `llm/pricing.py` con la nuova data. Un modello senza prezzo blocca l'avvio, così nessuna run resta senza costo.
- **Da rivedere quando:**
  - le prime run vere mostrano il costo reale per test;
  - si prepara la beta con dati di clienti, per il vincolo dei dati in UE;
  - MOT-02 confronta Haiku e Opus sulla qualità dei commenti.
