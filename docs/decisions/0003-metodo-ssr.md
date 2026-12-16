# 0003 · Metodo SSR per "Lo compreresti?" in italiano

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo (custode delle decisioni sul motore)

## Contesto
Il motore "Lo compreresti?" (MOT-02) deve trasformare il commento scritto di un cliente simulato in un'intenzione d'acquisto e poi in sì / forse / no. Chiedere direttamente un voto da 1 a 5 funziona male: i modelli rispondono quasi sempre 3 e la distribuzione non somiglia a quella delle persone vere.

Fonti lette per questa decisione:
- il paper *LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings*, Maier et al., PyMC Labs con Colgate-Palmolive, arXiv:2510.08338 (v3, ottobre 2025);
- il repo `pymc-labs/semantic-similarity-rating`, licenza Apache 2.0 nel file LICENSE (README e `pyproject.toml` dicono MIT: fa fede il file LICENSE).

Cosa dice il paper, in breve:
- **Metodo SSR**: il modello scrive un commento libero, che viene confrontato con 5 frasi di riferimento (una per livello 1–5) tramite embedding. Per ogni livello si calcola la similarità coseno, si sottrae la minima e si normalizza a somma 1 (eq. 8). Una temperatura facoltativa `p^(1/T)` allarga o stringe la distribuzione (eq. 9). Nello studio `ε = 0` e `T = 1`, e il risultato è la media su 6 set di frasi.
- **Risultati** su 57 sondaggi di prodotti per la cura della persona e 9.300 consumatori USA, con GPT-4o:
  - SSR raggiunge il 90% dell'affidabilità test-retest umana, con somiglianza tra distribuzioni KS = 0,88;
  - il voto diretto si ferma all'80% di affidabilità, con KS = 0,26.
- **Embedding usato:** `text-embedding-3-small` di OpenAI.
- **Limiti dichiarati dal paper:**
  - le frasi di riferimento sono state ottimizzate a mano su quei 57 sondaggi, e il paper **non le pubblica**;
  - la scelta dell'embedding conta;
  - replica bene le differenze per età e reddito, male quelle per genere e area;
  - è provato **solo in inglese su consumatori USA**.

## Opzioni considerate
**Codice**
1. Usare il pacchetto `semantic_similarity_rating` come dipendenza: porta con sé polars e beartype, e carica il modello di embedding in proprio, fuori da `llm/`.
2. Riscrivere la formula: sono circa 15 righe, con attribuzione al paper e al repo.

**Embedding.** Provati nel notebook i due modelli locali; il terzo è quello del paper.
1. `text-embedding-3-small` (OpenAI): è quello del paper, ma è a pagamento, è un servizio esterno e serve una chiave.
2. `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`: locale, gratuito, Apache 2.0, circa 470 MB.
3. `intfloat/multilingual-e5-base`: locale, gratuito, MIT, circa 1,1 GB.

**Da 1–5 a sì / forse / no**
1. Voto più probabile di ogni cliente, poi conteggio: perde l'incertezza che SSR conserva.
2. Somma delle probabilità: sì = P(4)+P(5), forse = P(3), no = P(1)+P(2), con la stessa logica "top-2-box" delle ricerche di mercato.
3. Solo il 5 come "sì" ("top-box"): più prudente, ma butta via il 4 ("probabilmente lo comprerei").

## Risultati della prova
Notebook `apps/api/notebooks/ssr_italiano.ipynb`. Il setup:
- un prodotto inventato;
- 10 commenti scritti a mano, due per livello, ciascuno con il livello che volevamo esprimere;
- 3 set di frasi italiane, scritte da zero perché il paper non pubblica le sue.

Misure:
- **correlazione**: tra il livello atteso dalla distribuzione e il livello voluto;
- **errore**: medio, in livelli;
- **ampiezza**: differenza tra il livello atteso più alto e il più basso.

| Modello | Set | Correlazione | Errore | Ampiezza |
|---|---|---|---|---|
| MiniLM-L12 | A | 0,94 | 0,49 | 2,68 |
| MiniLM-L12 | B | 0,97 | 0,57 | 2,52 |
| MiniLM-L12 | C | 0,97 | 0,58 | 2,33 |
| MiniLM-L12 | media dei 3 | **0,97** | **0,48** | 2,42 |
| e5-base | A | 0,90 | 0,61 | 2,14 |
| e5-base | B | 0,90 | 0,65 | 2,23 |
| e5-base | C | 0,81 | 1,01 | 1,26 |
| e5-base | media dei 3 | 0,95 | 0,69 | 1,74 |

Cosa si vede:
- Entrambi i modelli **ordinano bene** i commenti.
- Entrambi **schiacciano verso il centro**: un commento da 1 esce intorno a 1,9, uno da 5 intorno a 4,1. Con e5 l'effetto è più forte e dipende molto dal set di frasi (set C).
- La media dei 3 set dà con MiniLM l'errore più basso e rende il risultato meno dipendente da un singolo set.

**Limite della prova.** Sono 10 commenti scritti dalle stesse persone che hanno scritto le frasi di riferimento, quindi rischiano di somigliarsi più di quanto farebbero commenti veri. La prova dice che il metodo funziona in italiano su testi chiari. Non dice quanto è preciso su clienti reali.

## Decisione
- **Codice:** riscriviamo la formula SSR in `apps/api/motore/` (MOT-02), con `ε = 0` e `T = 1` come nel paper, citando paper e repo. Non aggiungiamo il pacchetto di PyMC Labs come dipendenza.
- **Frasi di riferimento:** i 3 set italiani A, B e C del notebook, con la media delle distribuzioni come nel paper. Sono una prima versione: si rivedono con i commenti veri raccolti in VAL-01/VAL-02.
- **Embedding:** `paraphrase-multilingual-MiniLM-L12-v2`, in locale. Ha dato i risultati migliori, è gratuito e tiene i testi sul nostro server in UE. Come ogni modello, si carica solo tramite `apps/api/llm/` (regola 2 dell'architettura), così si può passare a un embedding a pagamento cambiando una variabile.
- **Sì / forse / no:** opzione 2. Sì = P(4)+P(5), forse = P(3), no = P(1)+P(2), sommando le distribuzioni di tutti i clienti simulati del test.
- **Cosa mostrare all'utente:** queste percentuali sono "grezze". Prima che le veda l'utente, servono un intervallo e un indice di affidabilità (MOT-04) e, appena ci sono i dati, la correzione per l'ottimismo dei clienti simulati (VAL-03).

## Conseguenze
- MOT-02 ha formula, frasi, modello e regola sì/forse/no già decisi, e un notebook da cui partire.
- L'API in produzione dovrà installare PyTorch e caricare il modello, che pesa circa 460 MB su disco. Va verificato in INF-04 che il piano Railway regga immagine e memoria. Se non ci sta, si passa a un embedding via API tramite `llm/`, senza toccare il motore.
- La temperatura `T` è il primo parametro da calibrare con le risposte vere, perché corregge lo schiacciamento verso il centro.
- Il questionario di VAL-01 chiede a ogni persona un commento libero e poi un voto da 1 a 5. È il dato giusto per misurare SSR su testi veri in italiano: confrontare il voto stimato dal commento con il voto dato dalla persona.
- **Da rivedere quando** sono disponibili le risposte vere di VAL-02:
  - se la correlazione tra voto stimato e voto dato è bassa, si riscrivono le frasi o si cambia embedding;
  - se va bene, si fissa `T`.
