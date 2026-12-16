# Validazione del motore (VAL-01)

Questa cartella contiene il materiale per verificare se il motore "Lo compreresti?" ordina i prodotti come le persone vere. La preparazione è in VAL-01, il confronto in VAL-02, il report in VAL-03.

Nessun dato in questa cartella è inventato: tutto è stato rilevato a mano il 2026-12-16, con fonte e data. I dati che non si trovavano sono vuoti.

## Contenuto

| File | Cosa contiene | Chi lo compila |
|---|---|---|
| `README.md` | Il metodo (questo file) | — |
| `prodotti/prodotto-NN.json` | Le schede dei prodotti usati nella validazione, nel formato di input del motore | Il team, a mano |
| `esclusi/` | Schede rilevate ma escluse dalla validazione, con il motivo in `note-rilevazione.md` | — |
| `segnali-mercato.csv` | Segnali pubblici di ogni prodotto rilevato, con link e data | Il team, a mano |
| `note-rilevazione.md` | Come è stato scelto ogni dato, dubbi, sottocategorie Amazon e correzioni | Il team, a mano |
| `questionario.md` | Testo del questionario per le persone della rete (Google Form) | — |

## Perché due fonti

Il prototipo vale solo se il motore indovina. Trovare 50 persone vere costa tempo e soldi, quindi usiamo due fonti più semplici:

1. **Segnali di mercato**: dati pubblici su prodotti italiani già in vendita (voto medio, numero di recensioni, posizione in classifica su Amazon.it o sullo shop del brand).
2. **Persone della rete**: un questionario breve a 15–20 persone conosciute dal team, con commento scritto e intenzione d'acquisto.

Le due fonti si confrontano con il motore **separatamente**: non si sommano.

## 1. Scegliere i prodotti

Servono **5–8 prodotti reali, italiani, già in vendita**, tutti food oppure tutti beauty, e simili tra loro: per esempio sei creme viso o sei confezioni di pasta. Se sono troppo diversi, la classifica dice poco.

Criteri:
- stessa categoria e uso simile (un consumatore potrebbe sceglierne uno al posto dell'altro);
- fascia di prezzo simile;
- in vendita online, con una pagina pubblica da cui copiare la descrizione;
- presenti sulla stessa fonte di segnali (meglio se tutti su Amazon.it), così i numeri sono confrontabili;
- non tutti famosissimi: se le persone conoscono già il marchio, rispondono al marchio e non alla scheda.

### Prodotti scelti

Categoria: beauty, crema viso idratante quotidiana di brand italiani. Il team ne ha scelti 7, poi ne ha escluso uno dopo la rilevazione:

| id | Prodotto | Nel questionario | Nella classifica di mercato |
|---|---|---|---|
| prodotto-01 | Equilibra Aloe Crema Viso Idratante, 75 ml | sì | sì |
| prodotto-02 | Omia Crema Viso Eco Bio all'Aloe Vera, 75 ml | no | no: non è in vendita e non ha prezzo (`esclusi/`) |
| prodotto-03 | BioNike Defence Hydra Crema Idratante Leggera, 50 ml | sì | sì |
| prodotto-04 | Bioearth The Beauty Seed Crema Idratante Attiva 24h, 50 ml | sì | sì |
| prodotto-05 | Biofficina Toscana Emulsione Viso Antiossidante, 50 ml | sì | sì |
| prodotto-06 | L'Erbolario Crema Viso Idratante, 50 ml | sì | no: su Amazon.it è in un'altra sottocategoria |
| prodotto-07 | Bottega Verde Aloe Crema Viso 24 Ore, 50 ml | sì | sì |

Quindi:
- **persone della rete e motore**: 6 prodotti, 15 coppie;
- **segnali di mercato e motore**: 5 prodotti, 10 coppie.

Il confronto usa solo le schede in `prodotti/`. Le righe di prodotto-02 restano nel CSV perché sono dati rilevati.

## 2. Compilare le schede prodotto

Ogni file in `prodotti/` è una scheda nel formato di input del motore, cioè la scheda dello step 1 (B1). I campi seguono la issue S1-01:

| Campo | Tipo | Cosa scrivere |
|---|---|---|
| `id` | testo | `prodotto-NN`. È la chiave usata nel CSV dei segnali |
| `nome` | testo | Nome del prodotto come appare in vendita |
| `categoria` | testo | `food`, `beauty` oppure `altro` |
| `descrizione` | testo | Descrizione che vedrebbe un consumatore, copiata o riassunta dalla pagina del prodotto |
| `confezione` | testo | Formato e confezione (es. peso, volume, numero di pezzi, tipo di contenitore) |
| `prezzo_indicativo` | numero o `null` | Prezzo in euro rilevato alla data della scheda |
| `canale_vendita` | testo | Dove si compra (es. sito del brand, Amazon.it, supermercato) |
| `immagine_url` | testo o `null` | Facoltativo: link all'immagine del prodotto |
| `fonte_scheda.url` | testo | Pagina da cui sono presi descrizione e prezzo |
| `fonte_scheda.data` | testo | Data della rilevazione, formato `AAAA-MM-GG` |

`id` e `fonte_scheda` servono alla validazione e non al motore: VAL-02 passa al motore solo gli altri campi.

**Il formato è provvisorio.** Lo schema definitivo arriva con S1-01 (schema Pydantic della scheda prodotto) e MOT-02 (input del motore). Se cambia, si aggiornano le schede prima di VAL-02.

La **stessa scheda** va al motore e alle persone del questionario: stesso testo, stessa confezione, stesso prezzo. Altrimenti il confronto non regge.

## 3. Raccogliere i segnali di mercato

Tutto va in `segnali-mercato.csv`, una riga per prodotto e per fonte:

| Colonna | Cosa scrivere |
|---|---|
| `prodotto` | L'`id` della scheda (es. `prodotto-01`) |
| `fonte` | Da dove viene il dato (es. `amazon.it`, `shop del brand`) |
| `url` | Link alla pagina esatta da cui si legge il dato |
| `data` | Giorno della rilevazione, formato `AAAA-MM-GG` |
| `voto_medio` | Voto medio delle recensioni, come mostrato (es. su 5). Vuoto se non ci sono recensioni |
| `n_recensioni` | Numero di recensioni o valutazioni. `0` se la pagina non ne ha, vuoto se il dato non si trova |
| `posizione_classifica` | Solo il numero della posizione nella classifica dei più venduti (es. `88`). Vuoto se non c'è |

Regole:
- si rilevano tutti i prodotti **nello stesso giorno**, perché la posizione in classifica cambia di continuo;
- la sottocategoria della classifica (es. "Creme da giorno per il viso") si scrive in `note-rilevazione.md`;
- un dato che non si trova si lascia vuoto, non si stima;
- per i decimali si usa il punto (`4.3`, non `4,3`).

## 4. Il questionario alle persone della rete

Il testo è in `questionario.md`. Per ogni prodotto la persona legge la scheda, scrive **prima un commento libero** e **solo dopo** sceglie l'intenzione d'acquisto da 1 a 5. È lo stesso ordine del motore, che genera un commento e lo converte in voto.

- **15–20 persone**, che comprano davvero prodotti della categoria scelta.
- **Nessun dato personale**: il modulo non raccoglie nome né email. Si chiedono solo fascia d'età e area, per confrontarle con i profili simulati.
- **Ordine dei prodotti**: si preparano due versioni del modulo con i prodotti in ordine diverso (A e B, una al contrario dell'altra), da mandare in modo alterno. Così il primo prodotto non è sempre lo stesso.
- **Prova**: prima dell'invio il questionario si fa provare a 2 persone (vedi la checklist in `questionario.md`).

Le risposte si esportano dal Google Form in CSV. Il formato del file per VAL-02 si decide in quella issue. Il file con le risposte non contiene nomi né email.

## 5. Come si costruiscono le classifiche

**Criterio fissato il 2026-12-16, prima di raccogliere le risposte e di lanciare il motore** (deciso per Lorenzo). Non si cambia dopo aver visto i risultati: se servisse cambiarlo, si scrive qui il perché e si riportano anche i risultati con il criterio originale.

Per ogni fonte si mettono i prodotti in ordine dal più forte al più debole:

- **Persone della rete**: media dell'intenzione d'acquisto (1–5) per prodotto, su tutte le risposte valide.
- **Motore**: media del voto 1–5 per prodotto, cioè il valore atteso della distribuzione SSR (ADR 0003) mediato sui 200 clienti simulati e sulle 3 ripetizioni (ADR 0006). È la stessa scala delle persone. Target: tutta Italia di 18–79 anni (il predefinito dello step 2). Seed della run: `20261216`.
- **Segnali di mercato**:
  1. si usa solo **Amazon.it**. Sullo shop del brand i voti sono pochi (es. 1 o 11 recensioni) e mancano per metà dei prodotti;
  2. si ordinano per **posizione in classifica** solo i prodotti nella stessa sottocategoria nello stesso giorno: 01, 03, 04, 05 e 07 in "Creme da giorno per il viso";
  3. il **numero di recensioni** si riporta come seconda classifica, solo come controllo. prodotto-04 e prodotto-05 ne hanno 0 tutti e due, quindi lì c'è un pareggio;
  4. il **voto medio** si riporta ma non si usa per ordinare: misura quanto piace un prodotto a chi l'ha già comprato, non quanto si vende.

**Fonte primaria: le persone della rete.** Rispondono alla stessa domanda del motore, davanti alla stessa scheda. I segnali di mercato sono un confronto indiretto (vedi "Limiti") e si riportano come secondo controllo. La soglia per andare avanti va superata almeno sulla fonte primaria.

## 6. Come si confrontano

Si confrontano le classifiche **a coppie**: per ogni coppia di prodotti (A, B) si guarda se il motore e la fonte mettono A e B nello stesso ordine. Il risultato è "coincide in X coppie su Y" (con 5 prodotti Y = 10, con 6 prodotti Y = 15). VAL-02 calcola anche la correlazione di Spearman.

Le coppie in cui una delle due classifiche dà un pareggio non si contano come coincidenti né come non coincidenti: si tolgono dal totale Y e si riportano a parte (es. "6 su 9, più 1 pareggio"). C'è pareggio quando due medie sono uguali arrotondate a due decimali.

Soglie, dal documento di progetto (`docs/contesto-progetto.md`):
- **almeno 7 coppie su 10** coincidenti: riferimento per andare avanti;
- **meno di 5 su 10**: ci si ferma.

Con un numero di prodotti diverso da 5 si usa la stessa proporzione (70% e 50%), arrotondando la soglia del 70% per eccesso: con le persone (15 coppie) servono **almeno 11 coppie su 15**, con il mercato (10 coppie) **almeno 7 su 10**. La correlazione di Spearman si riporta ma non decide.

## Limiti da dichiarare nel report

- **Campione piccolo**: 15–20 persone della rete del team non rappresentano la popolazione italiana e conoscono chi fa il test.
- **I segnali di mercato sono indiretti**: misurano il successo di un prodotto (distribuzione, marchio, pubblicità), non l'intenzione d'acquisto davanti a una scheda.
- **Pochi prodotti**: con 5–6 prodotti una o due coppie spostano molto il risultato.
- **Disponibilità su Amazon.it**: alla rilevazione prodotto-05 non era disponibile e prodotto-04 era venduto solo da un terzo a un prezzo più alto di quello del brand. Le loro posizioni basse dicono anche questo, non solo quanto piacciono.
- **Clienti simulati ottimisti**: il motore gradisce tutto più delle persone vere. Per questo si confrontano le classifiche e non le percentuali.
