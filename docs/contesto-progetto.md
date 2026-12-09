# Campione — contesto del progetto

> File di contesto per persone e agenti AI che lavorano su Campione. Sintesi di due documenti del 4 nov 2026: *Campione: analisi di settore e business plan* e *Simulatore di clienti: parere e concorrenti*. I numeri sono ipotesi da validare.

## In una frase
Campione è un **simulatore di clienti con l'AI**: aiuta brand e negozi a capire se un prodotto venderà, a quale prezzo e quale variante preferiscono i consumatori, **prima di produrlo o lanciarlo**. Si concentra sui **consumatori italiani**.

## Come funziona: due modalità e un ciclo
1. **Prodotto con storico di vendite** → modello di previsione su vendite e prezzo migliore, con i dati del cliente presi tramite collegamento al suo negozio (Shopify, WooCommerce, Amazon).
2. **Prodotto nuovo, senza storico** → **clienti simulati** (profili AI coerenti con la popolazione italiana) danno una prima stima. Poi **15–20 interviste online fatte dall'AI a consumatori veri** (panel a pagamento, es. Prolific) la correggono.
3. **Ciclo dopo il lancio** → le vendite vere tornano nel modello. Un prodotto nuovo diventa così un prodotto con storico, e ogni test rende il panel più preciso.

Vincolo del team: **tutto online, nessuna visita in azienda, budget quasi zero.**

## Features principali (bozza del team)
> Idea di partenza, non ancora definitiva: le features e il loro ordine possono cambiare.

| # | Feature | Cosa fa | Note e punti aperti |
|---|---|---|---|
| 1 | **Pricing** | Simula la fascia di prezzo che funzionerebbe meglio sul mercato per quel prodotto, usando dati storici e prodotti simili. Può dividere il risultato per fascia d'età (es. sotto i 30 anni 30 €, sopra i 40 anni 40 €, sopra i 60 anni 35 €) | Da decidere se dividere per età o anche per altri segmenti. Attenzione: i modelli tendono a esagerare le differenze tra segmenti (da 2 a 4 volte), quindi le stime per segmento vanno verificate con persone vere |
| 2 | **"Lo compreresti?"** | I clienti simulati rispondono sì, no o forse, e il risultato mostra la percentuale di ciascuna risposta insieme a un indice di affidabilità della stima | Da definire come si calcola l'affidabilità, per esempio da quanto le stime passate hanno coinciso con la realtà. Dato che i clienti simulati gradiscono tutto più delle persone vere, i "sì" vanno corretti con la calibrazione |
| 3 | **Preview** | Grafico con l'andamento previsto di vendite e prezzo nel tempo, partendo dal prezzo scelto nella feature Pricing e usando lo storico di prodotti simili | Per i prodotti nuovi la previsione si basa su prodotti simili, quindi serve un margine di errore visibile sul grafico |
| 4 | **Persone vere** | Confronta le percentuali dei clienti simulati con le risposte di N persone reali a un sondaggio o a un'intervista | È anche il modo per raccogliere i dati di calibrazione del panel italiano, cioè il vantaggio principale. Da decidere quante persone servono per ogni test (es. 15–20) |
| 5 | **Review** | Riassume i risultati e dice se l'analisi è ok, oppure lascia cambiare i parametri (prezzo, target, confezione…) per confrontare gli scenari | Da decidere se è una schermata a sé o un passaggio finale delle altre features |

Le features 1–3 corrispondono alla parte simulata. La 4 corrisponde al dialogo dal vivo e la 5 chiude il ciclo.

## Settori in cui funziona meglio
| Settore | Voto (su 25) | Perché |
|---|---|---|
| **E-commerce / D2C** (brand che vendono online) | 20 | Dati pubblici e storico del cliente si ottengono online. In Italia ci sono 87.000 imprese con e-commerce e circa 61.000 negozi Shopify |
| Tech: software e app | 19 | Mercato globale e clienti abituati a comprare online, ma molto affollato |
| Cosmetica | 17 | 16,5 mld € di fatturato in Italia e buone prove scientifiche sui test di prodotto. Molte vendite però passano dai negozi fisici |
| Food & beverage | 15 | 52.414 imprese, ma vendono soprattutto tramite la grande distribuzione, i cui dati sono costosi (NielsenIQ) |
| Elettronica di consumo | 15 | Molte recensioni disponibili, ma pochi produttori italiani |

**Target pratico:** brand **food e beauty italiani che vendono online** (soprattutto su Shopify) e lanciano prodotti spesso. In secondo piano le **agenzie di comunicazione**, che oggi creano le personas a mano con i chatbot.

## Tre modi di venderlo (decisione aperta)
| | Soluzione | Per chi | Ricavi | Stato |
|---|---|---|---|---|
| A | App Shopify che unisce previsione e simulazione | Negozi online italiani | Abbonamento 49 / 149 / 399 € al mese | Consigliata dal business plan, **da rimandare** secondo il parere: il campo è già affollato |
| B | **Studi a pagamento sui prodotti nuovi**, fatti in parte a mano | Brand food e cosmetica | 390 € per uno studio simulato, 1.490 € con 20 interviste vere | **Punto di partenza consigliato dal parere**: incassa subito e crea dati di calibrazione |
| C | Utenti simulati per team di prodotto tech | Startup e software house europee, in inglese | Abbonamento 79 / 249 € al mese | Sconsigliata: concorrenti molto finanziati |

Direzione attuale: **partire da B come servizio**. Dopo 20–30 studi pagati si costruisce il prodotto self-service: A come app "testa prima di produrre" dentro Shopify, oppure un'API. Due possibili virate: un **panel italiano via API/MCP per le agenzie** e i **test pre-lancio per brand italiani che vendono all'estero**.

## Cosa ci differenzia
La tecnologia non è il vantaggio: il metodo più validato (PyMC Labs con Colgate) è open source. Il vantaggio sono:
1. **Panel di consumatori italiani calibrato su risposte vere.** Per l'Italia non esistono ancora verifiche pubblicate.
2. **Margine di errore dichiarato su ogni stima**, per esempio "questa classifica ha coinciso con quella reale 7 volte su 10".
3. **Ciclo previsione → vendite reali dopo il lancio**, il dato più raro del settore.
4. **Test prima che il prodotto esista** (nome, confezione, prezzo). Le app Shopify prevedono solo prodotti già in bozza nel catalogo.
5. Lingua italiana, dati in UE e un rapporto diretto con le PMI.

## Concorrenti principali
- **Dentro Shopify:** Shopify SimGym (clienti AI sul negozio), Prediko (da 49 $ al mese), Swap, DontGuess (gratis), firstsale.
- **Ricerche con clienti simulati:** neuroflash Digital Twins (Germania), SYMAR (Rep. Ceca, da 99 € al mese), Synthetic Users, Artificial Societies, Listen Labs, Toluna, Simile, Aaru, Qualtrics.
- **In Italia:** solo servizi e agenzie (Reply, Ipsos, CBA), quindi più possibili clienti che concorrenti. Non c'è nessun prodotto self-service.

## Limiti da tenere presenti
- I clienti simulati funzionano bene per **ordinare idee di prodotto** in categorie comuni. Funzionano male per stimare segmenti e volumi, e tendono a **gradire tutto più delle persone vere**.
- Conviene chiedere un commento scritto e convertirlo in voto, invece di chiedere direttamente un voto da 1 a 5.
- **Licenze dei dataset:** Amazon Reviews 2023 non indica una licenza. Open Food Facts usa ODbL, con condivisione dei dati derivati.
- **Privacy:** lo storico del cliente richiede un accordo sul trattamento dei dati e server in UE.
- **Prolific:** va verificato quanti partecipanti italiani ci sono davvero.

## Dati e strumenti utili
Amazon Reviews 2023 (categorie Beauty e Grocery), Open Food Facts, Istat (profili demografici, CC BY 4.0), M5 di Walmart (per allenare le previsioni), Google Trends, Prolific (circa 2,9–4,3 $ a persona per 15 minuti, più la tariffa del 42,8%), codice PyMC su GitHub.

## Prossimi passi (10 settimane, circa 200 €)
1. **Settimane 1–3:** adattare PyMC all'italiano con profili Istat. Far classificare 5 prodotti italiani già lanciati ai clienti simulati e a 50 persone vere, poi misurare quante classifiche coincidono.
2. **Settimane 3–6:** fare una lista di 50 brand food e beauty su Shopify. Offrire a 10 di loro uno studio gratis in cambio delle vendite reali, e presentare il panel a 5 agenzie.
3. **Settimane 6–10:** vendere studi a due prezzi (es. 290 € e 490 €) e confrontare le previsioni con le vendite reali.

**Criteri per decidere alla settimana 10**
- Almeno 5 studi pagati e almeno 7 classifiche su 10 coincidenti → continuare con B e iniziare il prodotto self-service.
- Le agenzie comprano più dei brand → virare sul panel via API.
- Meno di 2 studi pagati → rivedere target o prezzo.
- Meno di 5 classifiche su 10 coincidenti → fermarsi.

## Glossario
- **Clienti simulati / panel simulato:** profili AI che rispondono come consumatori.
- **Dialogo dal vivo:** interviste moderate dall'AI a persone vere reclutate su un panel.
- **Calibrazione:** correggere il panel simulato usando le risposte vere.
- **Storico:** dati di vendita passati del cliente.
