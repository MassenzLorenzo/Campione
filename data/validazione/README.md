# Validazione del motore (VAL-01)

Questa cartella contiene il materiale per verificare se il motore "Lo compreresti?" ordina i prodotti come le persone vere. La preparazione è in VAL-01, il confronto in VAL-02, il report in VAL-03.

Nessun dato in questa cartella è inventato: i campi vuoti si compilano a mano, con la fonte e la data.

## Contenuto

| File | Cosa contiene | Chi lo compila |
|---|---|---|
| `README.md` | Il metodo (questo file) | — |
| `prodotti/prodotto-NN.json` | Una scheda per prodotto, nel formato di input del motore | Il team, a mano |
| `segnali-mercato.csv` | Segnali pubblici di ogni prodotto, con link e data | Il team, a mano |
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

Ci sono sei schede vuote (`prodotto-01` … `prodotto-06`). Con 5 prodotti le coppie da confrontare sono 10, con 6 sono 15. Se un prodotto non ha abbastanza segnali, si toglie e si resta con 5. Se servono più schede, si copia un file vuoto e si cambia l'`id`.

## 2. Compilare le schede prodotto

Ogni file in `prodotti/` è una scheda nel formato di input del motore, cioè la scheda dello step 1 (B1). I campi seguono la issue S1-01:

| Campo | Tipo | Cosa scrivere |
|---|---|---|
| `id` | testo | Già compilato (`prodotto-01` …). È la chiave usata nel CSV dei segnali |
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
| `voto_medio` | Voto medio delle recensioni, come mostrato (es. su 5). Vuoto se non c'è |
| `n_recensioni` | Numero di recensioni o valutazioni. Vuoto se non c'è |
| `posizione_classifica` | Posizione nella classifica dei più venduti della categoria. Vuoto se non c'è |

Regole:
- si rilevano tutti i prodotti **nello stesso giorno**, perché la posizione in classifica cambia di continuo;
- se la classifica è di una sottocategoria, il link in `url` deve permettere di capire quale;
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

Per ogni fonte si mettono i prodotti in ordine dal più forte al più debole:

- **Persone della rete**: media dell'intenzione d'acquisto (1–5) per prodotto.
- **Motore**: quota di "sì" per prodotto, o media del voto 1–5, secondo quanto deciso in MOT-02. Si usano seed fissi.
- **Segnali di mercato**: *proposta da confermare con Lorenzo prima di vedere i risultati*:
  1. posizione in classifica, se tutti i prodotti sono nella stessa classifica della stessa fonte nello stesso giorno;
  2. altrimenti numero di recensioni sulla stessa fonte, come indicatore approssimato delle vendite;
  3. il voto medio si riporta ma non si usa per ordinare, perché misura quanto piace un prodotto a chi l'ha già comprato, non quanto si vende.

Il criterio va scritto qui **prima** di raccogliere le risposte e di lanciare il motore, così non si sceglie quello che dà il risultato migliore.

## 6. Come si confrontano

Si confrontano le classifiche **a coppie**: per ogni coppia di prodotti (A, B) si guarda se il motore e la fonte mettono A e B nello stesso ordine. Il risultato è "coincide in X coppie su Y" (con 5 prodotti Y = 10). VAL-02 calcola anche la correlazione di Spearman.

Le coppie in cui una delle due classifiche dà un pareggio non si contano come coincidenti né come non coincidenti: si tolgono dal totale Y e si riportano a parte (es. "6 su 9, più 1 pareggio"). *Proposta da confermare con Lorenzo.*

Soglie, dal documento di progetto (`docs/contesto-progetto.md`):
- **almeno 7 coppie su 10** coincidenti: riferimento per andare avanti;
- **meno di 5 su 10**: ci si ferma.

Con un numero di prodotti diverso da 5 si usa la stessa proporzione (70% e 50%).

## Limiti da dichiarare nel report

- **Campione piccolo**: 15–20 persone della rete del team non rappresentano la popolazione italiana e conoscono chi fa il test.
- **I segnali di mercato sono indiretti**: misurano il successo di un prodotto (distribuzione, marchio, pubblicità), non l'intenzione d'acquisto davanti a una scheda.
- **Pochi prodotti**: con 5–8 prodotti una o due coppie spostano molto il risultato.
- **Clienti simulati ottimisti**: il motore gradisce tutto più delle persone vere. Per questo si confrontano le classifiche e non le percentuali.
