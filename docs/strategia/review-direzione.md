# Review della direzione: verticale, modello di business e go-to-market

**Task:** STR-01 (#41) · **Data:** 16 dicembre 2026 · **Stato:** scelte approvate da Lorenzo il 16/12/2026; resta il pitch di 2 minuti al team.
**Autore:** Pietro Bonfada.

> Regola di questa review: ogni numero ha una fonte con data di consultazione, oppure è segnato **non verificabile / dato mancante** / **ipotesi**. Le ricerche web sono state fatte il 16 dicembre 2026.
> **Conversazioni:** non fatte. Approvate da Lorenzo il 16/12/2026: sono sostituite da una **ricerca desk ponderata** in [`ricerca-desk-ponderata.md`](ricerca-desk-ponderata.md): fonti divise tra 100% verificabili e non 100% verificabili, senza stimare noi i dati mancanti. Le conversazioni passano a GTM-01 (#45).

## 1. Verticale

### 1.1 Criteri di punteggio (proposta)

I voti su 25 del documento di contesto nascono da criteri non scritti. Qui li rendiamo espliciti: cinque criteri da 1 a 5, sommati.

| Criterio | Cosa misura |
|---|---|
| **Canale online** | Quanto il settore vende già online e ha bisogno di decidere prezzi, confezioni e varianti per il canale digitale |
| **Frequenza di lancio** | Quanti prodotti nuovi testare prima di produrli |
| **Dati e segnali** | Quanto è facile trovare recensioni, schede prodotto e storico a costo basso o zero |
| **Raggiungibilità** | Quanto è facile contattare online chi decide, con budget di contatto zero |
| **Spazio competitivo** | Quanto è libero il posto per un panel italiano calibrato e con margine d'errore dichiarato |

I punteggi sono un indice di priorità basato su dati pubblici verificati, non misure. La ponderazione completa con criteri, pesi, regole di punteggio, fonti 100% verificabili e dati mancanti è in [`ricerca-desk-ponderata.md`](ricerca-desk-ponderata.md).

### 1.2 Tabella aggiornata

| Settore | Voto prima (/25) | Voto proposto (/25) | Perché e cosa è cambiato |
|---|---:|---:|---|
| **E-commerce / D2C** (categoria trasversale) | 20 | **20** | Confermato. Le aziende italiane con e-commerce sono 87.000 nel 2026 (-4,4%), oltre il 90% micro o piccole; 47.000 società di capitale (54% del totale) generano il 96,1% del fatturato. Il numero misura siti con carrello, non solo brand. |
| **Cosmetica / beauty** | 17 | **18** | Alzato di 1. È il settore con la maggiore incidenza di e-commerce sul totale delle proprie aziende (35,3%, Netcomm-Cribis 2026); fatturato 2025 18 mld € (+2,5%), export 8,6 mld, consumi interni 12,8 mld (+3,2%), canali digitali +11,2%. E-commerce = 9,4% dei consumi 2024; le altre vendite passano da mass market, profumeria, farmacia e altri canali fisici (quote 2024 pubblicate). Dati pubblici su Open Beauty Facts (ODbL). |
| **Food & beverage** | 15 | **14** | Abbassato di 1. Industria 204 mld € nel 2025 (CREA) e 57.546 imprese attive a fine 2025 (-1,3%; 40,6% ditte individuali, 33,1% società di capitale; 9,1 addetti medi nell'alimentare). Secondo settore per società di capitale con e-commerce (4.712), ma i consumi domestici restano in supermercati/ipermercati/discount (quote ISMEA-NielsenIQ 2025) e l'incidenza % di aziende food con e-commerce **non è pubblicata**. In compenso è il settore con più nuovi prodotti monitorati (11.343 nel 2024, 7,8% del paniere GS1). |
| **Tech: software e app** | 19 | **19** | Non rivisto con fonti primarie in questa review: escluso dal target "brand food e beauty". Resta la categoria più affollata di concorrenti e la più difficile da raggiungere in italiano con budget zero. |
| **Elettronica di consumo** | 15 | **15** | Non rivisto con fonti primarie: pochi produttori italiani e acquisti guidati da specifiche tecniche. Fuori dal target pratico. |

**Scelta approvata da Lorenzo il 16/12/2026 (dettagli nell'ADR 0007):** primo verticale **beauty/cosmetica**, con **food & beverage come secondo verticale**. La ricerca desk ponderata dà **beauty 82/100 e food 78/100** con i pesi di base; il margine è di 4 punti e non è robusto (se si pesa più il mercato, il food supera il beauty). Le **agenzie** restano un canale alternativo da provare con 3 contatti e 5 contatti commerciali (GTM-01 #45), non il primo cliente. Motivo: la cosmetica ha la maggiore propensione al commercio online tra i settori misurati, lanci documentati e un tessuto di imprese più strutturato; il food vince su dimensione del mercato e nuovi prodotti ma ha canale online meno documentato e molta frammentazione. **Nessuna delle due scelte è validata con clienti veri.**

### 1.3 Verifica delle fonti dei numeri citati

| Numero nel documento | Valore trovato | Fonte (consultata il 16/12/2026) | Data | Esito |
|---|---|---|---|---|
| **87.000 imprese con e-commerce** | **87.000** aziende attive con un proprio canale e-commerce nel 2026 (-4,4% da 91.000 nel 2025); 21.717 ingressi e 23.211 uscite; 47.000 società di capitale; oltre 90% micro e piccole; incidenza per settore: cosmetica 35,3%, giocattoli 33,5%, editoria 24,7% | [Netcomm, comunicato dell'Osservatorio siti e-commerce con Cribis](https://www.consorzionetcomm.it/quasi-22-000-nuove-aziende-italiane-sono-andate-online-nellultimo-anno-oltre-il-90-di-queste-sono-micro-piccole-imprese/) | 4 maggio 2026 | **Confermato**, con perimetro "siti con carrello" |
| **~61.000 negozi Shopify in Italia** | **Non esiste un dato ufficiale Shopify per paese.** Stime di terze parti il 15 dicembre 2026: Store Leads **64.042** negozi live in Italia (4 dicembre 2026); StoreRadar 47.587 (di cui 43.345 live); ShopRank 49.795 verificati; EachSpy 52.181; MyLeadFox 34.965; AdLibrarySpy 87.282. | [Store Leads Italia](https://storeleads.app/reports/shopify/IT/top-stores), [StoreRadar](https://www.storeradar.io/shopify-stores/country/italy), [ShopRank](https://shoprank.com/countries/italy/shopify-stores), [EachSpy](https://www.eachspy.com/shopify/stores-in-italy), [MyLeadFox](https://myleadfox.com/directory/italy/shopify) | 4–15 dicembre 2026 | **Non verificato come numero esatto.** La cifra 61.000 sta dentro l'intervallo delle stime (35.000–87.000). Per i contatti usare una lista di terze parti consapevoli che il conteggio dipende dal metodo. |
| **16,5 mld € di fatturato cosmetica** | Il **fatturato 2025** è **18 mld €** (+2,5% consuntivo di settembre 2026; il preconsuntivo di marzo diceva +2,9%); export 8,6 mld (+4,1%), consumi in Italia 12,8 mld (+3,2%), filiera estesa 49 mld. **16,5 mld** è la **produzione 2024** (Rapporto Annuale 2025), non il fatturato. | [Cosmetica Italia, Scenario economico 2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Scenario-economico-2026.pdf) · [Rapporto Annuale 2025](https://www.cosmeticaitalia.it/centro-studi/Rapporto-Annuale-2025) · [comunicato Assemblea 2026](https://www.cosmeticaitalia.it/press-area/dettaglio-comunicato/Lindustria-cosmetica-in-Italia-cresce-crea-valore-e-guarda-al-futuro-fatturato-record-a-18-miliardi-di-euro.-Serve-una-strategia-nazionale-per-sostenerne-la-competitivita.) | 24 settembre 2026 · 9 luglio 2025 · 7 luglio 2026 | **Diverso:** il dato 16,5 mld nel documento è produzione 2024, non fatturato; aggiornare a 18 mld di fatturato 2025 |
| **52.414 imprese food & beverage** | **52.414 imprese attive** nell'industria alimentare e delle bevande, anno **2022**, 468.449 addetti; 85% micro (0-9 addetti), 57% prodotti da forno. Dato più recente: **57.546 imprese attive** a fine 2025 (65.928 registrate), -1,3% sul 2024; 40,6% ditte individuali, 33,1% società di capitale. Fatturato industria 2025: **204 mld €** (dato CREA). | [Fondazione Metes su dati Istat](https://www.fondazionemetes.it/imprese-e-multinazionali-nellindustria-alimentare) · [Rapporto CREA IAB 2026](https://www.crea.gov.it/it/-/industria-alimentare-e-bevande-204-miliardi-di-fatturato-nel-2025-crescono-valore-aggiunto-occupazione-ed-export) | novembre 2024 (dati 2022) · 24 novembre 2026 (dati 2025) | **Confermato per il 2022**, ma da aggiornare: a fine 2025 sono 57.546 e il fatturato è 204 mld € nel 2025 |
| "Molte vendite cosmetica passano dai negozi fisici" | **Verificato per il 2024:** consumi cosmetici per canale: mass market e altri incluso monomarca 41,1%, profumeria 20,7%, farmacia 16,6%, e-commerce **9,4%**, erboristeria 4,6%, acconciatura 2,7%, estetica 1,6%. La quota 2025 non è pubblicata. | [Cosmetica Italia, Rapporto Annuale 2025, p. 14](https://www.cosmeticaitalia.it/documenti/a_centrostudi/beauty_report/Rapporto-Annuale-25-sintesi.pdf) | 9 luglio 2025 | **Verificato (2024).** Nota: il rapporto ha un'incongruenza interna sulle vendite dirette (2,7% testo vs 3,3% grafico) |
| "Il food vende soprattutto tramite grande distribuzione, dati costosi (NielsenIQ)" | **Quote 2025 della spesa alimentare domestica** (dati come pubblicati, non sommati da noi): supermercati 40,5%, ipermercati 22,1%, liberi servizi 5,1%, discount 22,1%, dettaglio tradizionale 10,2%. Prezzo dei dati NielsenIQ: **non verificato**. | [ISMEA–NielsenIQ, 13 maggio 2026](https://www.ismeamercati.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/13855) | 13 maggio 2026 | **Parziale:** canali verificati; costo dei dati non verificato |

Fonti aggiuntive usate nel documento di progetto e verificate: [Prolific — pricing](https://www.prolific.com/pricing) e [help centre sul prezzo](https://researcher-help.prolific.com/en/articles/9cd998) (9 ottobre 2026); [Istat — note legali, CC BY 4.0](https://www.istat.it/it/note-legali); [Open Food Facts — condizioni di riuso ODbL/DbCL](https://world.openfoodfacts.org/data); [Amazon Reviews 2023 — dataset card senza licenza](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023); [M5 — regole Kaggle](https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules).

## 2. Modello di business

### 2.1 Confronto tra A, B e C con quello che sappiamo oggi

| | A — App Shopify | B — Studi a pagamento | C — Panel/API per team tech |
|---|---|---|---|
| **Cosa vendiamo** | Abbonamento self-service dentro Shopify | Uno studio su un prodotto nuovo, fatto in parte a mano | Simulazioni per team di prodotto, in inglese |
| **Prezzo di riferimento** | 49 / 149 / 399 € al mese (ipotesi del business plan) | 390 € studio simulato; 1.490 € con 20 interviste vere (ipotesi); il piano a 10 settimane cita anche 290 € e 490 €: **due listini incoerenti, da decidere** | 79 / 249 € al mese (ipotesi) |
| **Cosa sappiamo oggi** | Il campo è affollato: SimGym è dentro Shopify, Prediko parte da 49 $/mese, Swap/DontGuess/firstsale coprono parti vicine. Serve supporto, onboarding, infrastruttura e marketing continuativo. | Incassa subito, crea dati di calibrazione e permette di raccogliere vendite reali dopo il lancio. Il prototipo in 8 step è già la spina dorsale di B (descrizione → target → pricing → "Lo compreresti?" → margini → persone vere → review → dopo il lancio). | Concorrenti molto finanziati (Simile ~300 M$, Aaru, Listen Labs acquisita da Salesforce) e team in inglese: non è il punto di partenza con budget zero. |
| **Verdetto** | Rimandare: utile come prodotto successivo dopo 20–30 studi pagati | **Punto di partenza** | Rimandare; eventuale test solo con 3 agenzie in italiano, non come prodotto tech in inglese |
| **Cosa serve subito** | Integrazione Shopify, pagamenti, crediti | Report consegnabile, contatto diretto, interviste vere, chiarezza sui limiti | Vendite in inglese, integrazioni, sicurezza, costo di acquisizione |

**Proposta:** partire da **B** con il prototipo in 8 step. Il dettaglio del listino e dei test di prezzo va chiuso in GTM-01 (#45) prima del primo contatto commerciale, partendo dai due numeri incoerenti nel documento di contesto (390/1.490 € nella tabella B, 290/490 € nei prossimi passi).

### 2.2 Cosa riceve concretamente chi compra uno studio B

Il prototipo copre tutto il percorso, ma oggi step 6 e step 8 sono manuali. Uno studio pagato deve avere un **consegnabile chiaro**, per esempio:

1. **Report PDF** (REP-01 #43) costruito sui risultati dello studio: prodotto, target, fascia di prezzo, "Lo compreresti?", margini, verdetto e scenari; ogni percentuale con intervallo e indice di affidabilità; sezione fissa "Come leggere questi numeri" e "Metodo e limiti" (seed, modello, versione del prompt, data).
2. **Una call di 30–45 minuti** per leggere il report, spiegare i limiti e rispondere alle domande. È il pezzo "fatto a mano" del servizio B.
3. **File dei dati** (CSV) della run e delle risposte vere importate allo step 6, per trasparenza e per il ciclo con le vendite reali.
4. **Consegna in 5–10 giorni lavorativi** (ipotesi da confermare con i primi clienti), con revisione umana prima dell'invio.

Il livello **1.490 €** aggiunge **20 interviste vere** (da importare allo step 6; nel prototipo la raccolta non è automatica) e il confronto simulati/persone vere nel report. Il livello **390 €** è solo simulato, con l'avviso che i clienti simulati sono più ottimisti delle persone vere. Il report non promette vendite: stima il rischio, non garantisce il risultato.

### 2.3 Costo per studio (stima dichiarata)

MOT-01 (#7) e MOT-06 (#24) **non sono ancora chiusi**: questa è una **stima con ipotesi esplicite**, non un dato misurato. Va sostituita dal costo reale delle run appena MOT-01/MOT-06 esistono.

**Ipotesi di lavoro:**
- uno studio simulato = 3 run (Pricing, "Lo compreresti?", confronto scenari) × 500 clienti simulati = **1.500 risposte**;
- 800 token di input e 200 token di output per risposta = 1,2 M token input + 0,3 M token output;
- embedding: `paraphrase-multilingual-MiniLM-L12-v2` in locale (ADR 0003), costo zero; se si passasse a `text-embedding-3-small` di OpenAI, 0,02 $ per 1 M token (circa 0,001 $ per studio).

| Modello | Listino input / output (per 1 M token) | Costo modelli per studio (stima) | Fonte |
|---|---|---:|---|
| Claude Haiku 5.5 (prompt < 100k token) | 0,10 $ / 0,50 $ | **0,27 $** | [Anthropic, listino](https://platform.claude.com/docs/en/about-claude/pricing), consultato 16/12/2026 |
| GPT-5 mini | 0,25 $ / 2,00 $ | **0,90 $** | [OpenAI, listino](https://developers.openai.com/api/docs/pricing), consultato 16/12/2026 |
| GPT-4.1 mini | 0,40 $ / 1,60 $ | **0,96 $** | [OpenAI, listino](https://developers.openai.com/api/docs/pricing), consultato 16/12/2026 |
| GPT-6.3 Astra (premium) | 8,00 $ / 40,00 $ | **21,60 $** | [OpenAI, listino](https://developers.openai.com/api/docs/pricing), consultato 16/12/2026 |

Con un modello economico il costo modelli per studio sta **sotto 1 $** nelle ipotesi date; con un modello premium arriva a **circa 22 $**. Il criterio di DEC-01 (#38) "meno di 5 € di modelli a test" è raggiungibile solo con un modello economico e va misurato, non assunto. Il listino è in dollari: conversione in euro e IVA **da verificare** al momento dell'acquisto.

**Persone vere (Prolific)** — listino ufficiale:
- tariffa piattaforma: **42,857%** sopra il compenso ai partecipanti per un'azienda (42,8% arrotondato sul sito), 33,3% per accademici/non profit;
- compenso minimo 6 £ / 8 $ l'ora; raccomandato 9 £ / 12 $ l'ora. Per 15 minuti: 2 $ minimo o 3 $ raccomandato a persona;
- costo tutto compreso a persona: **2,86 $** al minimo, **4,29 $** al raccomandato (coerente con i 2,9–4,3 $ del documento);
- **20 interviste da 15 minuti**: 40 $ di compensi + 17,14 $ di fee = **57,14 $** al minimo; 60 $ + 25,71 $ = **85,71 $** al raccomandato (circa **53–80 €**, cambio da verificare). IVA sulla fee e screener scartati (minimo 0,14 $ ciascuno) sono extra.
- **Disponibilità italiana:** l'Italia è tra i paesi supportati; un tracker indipendente (Prolific Tea, dati del 14/12/2026) conta **5.322 partecipanti italiani attivi negli ultimi 90 giorni** su 282.789 totali (1,9%). **Non è un dato ufficiale** e non dice quanti rispondono a filtri di età/genere: va verificato con Prolific Audience Checker aperto un account. Anche l'italiano come lingua va filtrato.
- **Persone reali = dati personali:** serve base giuridica, informativa, consenso e accordo sul trattamento con Prolific. Da chiarire in DAT-02 (#36).

**Costo vivo per uno studio B**

| Voce | Studio 390 € (solo simulato) | Studio 1.490 € (20 interviste) |
|---|---:|---:|
| Modelli (ipotesi, modello economico) | < 1 € | < 1 € |
| Prolific (20 × 15 min, ipotesi; costo reale in `prolific.md` §1.3 dopo la prova pilota di VAL-04) | 0 € | ~53–80 € + IVA eventuale |
| Infrastruttura (Neon, Railway, Vercel) | ~0 € sul piano gratuito del prototipo | ~0 € |
| Tempo del team | **ipotesi non quantificata**: 1–2 giornate per studio | **ipotesi non quantificata**: 2–4 giornate per studio (raccolta e pulizia interviste) |
| **Margine lordo prima del tempo del team** | ~389 € | ~1.410 € |

I prezzi di 390 € e 1.490 € reggono i costi vivi stimati; il rischio vero è il **tempo del team** e il costo di acquisizione clienti, non i modelli o Prolific. Da confermare con MOT-01/MOT-06 e con i primi studi reali.

## 3. Mercato e concorrenti

Lista aggiornata il 16 dicembre 2026. "Copertura italiano" significa che il sito dichiara l'italiano o l'Italia; quando non c'è evidenza è scritto **non verificato**.

### 3.1 Dentro o vicino a Shopify

| Concorrente | Cosa offre | Prezzo | Italiano / Italia | Fonte |
|---|---|---|---|---|
| **Shopify SimGym** | AI shopper che provano tema e percorso di acquisto di un negozio Shopify (già in anteprima di ricerca) | Gratis da installare con quota mensile; poi 0,75 $ per simulazione singola, 1,50 $ per confronto temi | **No:** la scheda App Store indica lingua inglese; richiede tema Liquid e Shopify Network Intelligence | [Help Shopify SimGym](https://help.shopify.com/en/manual/online-store/simgym), [App Store](https://apps.shopify.com/simgym), consultati 16/12/2026 |
| **Prediko** | Previsione di domanda e inventario per negozi Shopify, non test di clienti simulati | Da **49 $/mese** (GMV < 100k $), poi 119 / 199 / 349 $… fino a 3.999 $/mese; add-on materiali da 20 $ | Non verificato; prodotto orientato al mercato anglofono | [Prediko pricing](https://prediko.io/pricing), 16/12/2026 |
| **Swap** | Non è più un test di prodotto: Swap Discovery (ex Vizby) misura la visibilità presso gli assistenti AI; Swap Global/Returns gestiscono spedizioni e resi | Discovery: piani Business/Growth/Scale, **prezzi non pubblicati**; Returns da **265 $/mese**; Global ~4% o meno + minimo mensile | Non verificato; mercato globale | [Swap Discovery](https://swap-commerce.com/help-centre/discovery/understanding-swap-discovery), [Swap Returns](https://apps.shopify.com/swap-shipping-returns), 16/12/2026 |
| **DontGuess** | Pianificazione quantità d'acquisto per nuovi prodotti di abbigliamento usando il catalogo Shopify; non usa clienti simulati | **Gratis** | Non verificato; pensato per moda/abbigliamento | [DontGuess](https://trydontguess.store/), [App Store](https://apps.shopify.com/dontguess), 16/12/2026 |
| **firstsale** | Personas, previsione di domanda senza storico e analisi immagini prodotto su Shopify | Era gratis + uso a consumo (tetto 30 $/30 giorni); **delistata dall'App Store il 24 novembre 2026** | Non verificato; prodotto ritirato | [firstsale](https://www.firstsale.app/), [scheda LetsMetrix](https://letsmetrix.com/app/firstsale), 16/12/2026 |

### 3.2 Ricerche con clienti simulati / synthetic users

| Concorrente | Cosa offre | Prezzo pubblico | Italiano / Italia | Fonte |
|---|---|---|---|---|
| **neuroflash Digital Twins** (Germania) | Personas/addestramento su oltre 1 M di profili reali; test contenuti, campagne e prodotti; API e MCP | Essential **42 €/mese** fatturato annualmente + IVA (1 gruppo, 6 twin); Pro **84 €/mese per utente** + IVA (3 gruppi, 10 twin); API pay-as-you-go da 0,20 €/1.000 crediti; Enterprise da 500 €/mese | Il sito dichiara **oltre 20 lingue, tra cui l'italiano**; qualità in italiano **non verificata** in modo indipendente | [neuroflash pricing](https://neuroflash.com/pricing), [Digital Twins](https://neuroflash.com/digital-twins), 16/12/2026 |
| **SYMAR** (Rep. Ceca, ex OpinioAI) | Survey, interviste, focus group e valutazione creativa con personas sintetiche; accento sulla memoria e sul pubblico | Project **99 €/mese** (400 crediti/mese, senza top-up); Program da **199 €/mese** (1.000+ crediti) | **Non verificato**; interfaccia e modelli in italiano non documentati pubblicamente | [SYMAR pricing](https://www.symar.ai/pricing), 16/12/2026 |
| **Synthetic Users** | Interviste qualitative con partecipanti sintetici, survey e concept test | Piani annuali da **12.500 $/anno**; intervista tipica 40–63 $; survey/concept all'8% del costo intervista | **Non verificato**; nessuna dichiarazione verificata di italiano/Italia | [Synthetic Users pricing](https://www.syntheticusers.com/pricing), 16/12/2026 |
| **Simile** | Simulazione di popolazioni e comportamenti di consumo su larga scala; partnership Gallup | **Non pubblico**, contratto enterprise; un listino AWS Marketplace per la piattaforma core è indicato a 15 M $ per 36 mesi (tetto per grandi contratti) | **Non verificato**; mercato prevalentemente USA | [Simile](https://simile.ai/), [FishDog — pricing Simile](https://fish.dog/news/simile-ai-pricing-what-does-it-cost-in-2026), 16/12/2026 |
| **Aaru** | Simulazione di audience per grandi imprese; modello comportamentale proprietario | **Non pubblico** | **Non verificato** | [FishDog market map](https://fish.dog/news/synthetic-research-platforms-the-2026-market-map), 16/12/2026 |
| **Artificial Societies** (UK) | Simulazione di reti sociali e opinione con 12–3.500 personas; survey, focus group e conjoint | **Non pubblico** (solo demo) | **Non verificato** | [societies.ai pricing](https://societies.ai/pricing), 16/12/2026 |
| **Toluna HarmonAIze Personas** | Personas sintetiche dal panel Toluna (oltre 81 M di persone) | **Non pubblico** | **Non verificato** | [Simsurveys — confronto](https://simsurveys.com/compare), [Jean Technologies](https://www.jeantechnologies.com/blog/best-synthetic-respondents-companies), 16/12/2026 |
| **Listen Labs** (USA, acquisita da Salesforce il 2/11/2026) | Interviste AI con persone reali dalla rete di oltre 50 M di persone, più "Listen Twins" sintetici; **non solo clienti simulati** | **Non pubblico**: abbonamento + crediti per partecipante; una quotazione riportata da un cliente è ~20.000 $/anno + 300–400 $ per sessione; mediana compratori ~21.875 $/anno (Vendr) | Dichiara oltre **120 lingue** (42 per l'intervistatore vocale); italiano probabilmente coperto, **da verificare** | [Listen Labs user guide](https://userguide.listenlabs.ai/), [Voicepanel — confronto](https://www.voicepanel.com/articles/customer-research-platforms-cost), 16/12/2026 |
| **Qualtrics Edge Audiences** | Panel sintetici da 50 a 10.000 risposte dentro Qualtrics, affiancati a quelli reali | **Non pubblico** (crediti via sales) | La pagina di supporto indica **solo popolazione USA in inglese**; italiano **non verificato** | [Qualtrics synthetic panels](https://qualtrics.com/support/survey-platform/distributions-module/synthetic-panels/), 16/12/2026 |

### 3.3 Italia

| Servizio | Cosa offre | Prezzo | Fonte |
|---|---|---|---|
| **Ipsos / Ipsos Doxa** | **Ipsos PersonaBot** (conversazioni con personas di segmentazione) e **synthetic data** per test di prodotto con approccio HI+AI; validazione proprietaria su 84 mercati e oltre 40.000 consumatori (50 persone reali + 150 sintetiche replicano 200 reali con correlazione +0,9) | Su richiesta | [Ipsos PersonaBot](http://www.ipsos.com/it-it/ipsos-personabot-soluzione-ai-migliorare-ricerca-segmentazione), 3 luglio 2025 · [Ipsos synthetic data](http://www.ipsos.com/it-it/ottimizzare-test-prodotto-synthetic-data), 9 ottobre 2025 |
| **Reply** | Offerta AI ampia (consulenza, dati, agenti); **nessun prodotto di synthetic personas/ricerca di prodotto pubblico trovato in questa review** | Su richiesta | **Non verificato** su questo specifico servizio |
| **CBA** | Società di consulenza e ricerca; **nessun prodotto self-service di clienti simulati trovato in questa review** | Su richiesta | **Non verificato** su questo specifico servizio |

**Conclusione mercato:** in Italia non ho trovato un prodotto self-service italiano con panel calibrato e margine d'errore dichiarato. Ci sono agenzie e istituti che offrono servizi su richiesta (Ipsos con strumenti globali, e fornitori associati Assirm come G&G Associated, Predicta e PEOPLE che dichiarano servizi AI/synthetic) e piattaforme estere che stanno aggiungendo l'italiano (neuroflash) o lingue multiple (Listen Labs), ma nessuna con una validazione pubblicata sull'Italia. La finestra esiste, ma **nessun dato desk dice se al cliente interessa abbastanza da pagare**: servono i primi contatti commerciali di GTM-01 (#45).

### 3.4 Cosa possiamo fare che loro non fanno

1. **Panel italiano calibrato su risposte vere italiane** con dati raccolti e verificabili in Italia. La letteratura e i concorrenti dichiarano accuratezza soprattutto su USA/UK o in inglese; per l'Italia non ho trovato verifiche pubblicate.
2. **Margine di errore e indice di affidabilità dichiarati su ogni numero** (regola 5 dell'architettura), non solo un punteggio di "accuratezza" proprietario.
3. **Ciclo previsione → vendite reali → calibrazione dopo il lancio** (step 8), il dato più raro.
4. **Test prima che il prodotto esista** (nome, confezione, prezzo) per PMI italiane, non solo per negozi già online.
5. **Prezzo e rapporto diretto** da servizio fatto in parte a mano, con report in italiano.

**Cautela:** i concorrenti dichiarano accuratezze alte (per esempio neuroflash 85–98%, Synthetic Users 85–92%, Artificial Societies ~86–90%) ma sono misure diverse e in gran parte auto-dichiarate. Non usare quei numeri per confrontarci né promettere di più ai clienti. Il vantaggio va dimostrato con VAL-02/VAL-03, non affermato.

## 4. Conversazioni con clienti possibili

**Stato: 0 conversazioni su 8, non più un bloccante di STR-01.** Le conversazioni richiedono persone vere e non si possono fare con un agente; su decisione approvata da Lorenzo il 16/12/2026 sono sostituite dalla ricerca desk ponderata in [`ricerca-desk-ponderata.md`](ricerca-desk-ponderata.md). Passano a GTM-01 (#45): i materiali preparati sono in `docs/strategia/conversazioni/`:

- `README.md`: obiettivo (5 brand food o beauty che vendono online + 3 agenzie), stato e regole di anonimato;
- `traccia-domande.md`: domande sul **problema** (come decidono prezzo e lancio oggi, quanto spendono, cosa è andato male), non sulla nostra soluzione;
- `modello-appunti.md`: modello anonimo con ID (per esempio `B-01`, `A-01`), solo tipo di azienda e ruolo, nessun nome, brand, email o telefono.

Cosa misurare in ogni conversazione: quanti lanci all'anno, chi decide, quali dati usano, quanto spendono in ricerche/consulenze, quale ultimo lancio è andato male e perché, se il problema esiste davvero e quanto pesa. Non presentare la soluzione prima di aver capito il problema; solo alla fine, se chiedono, dire in una frase cosa facciamo. Se e quando verranno fatte, aggregare i risultati in questa review (sezione 1) e nell'ADR 0007.

## 5. Rischi

### 5.1 Privacy e dati in UE

- **Dati dei clienti e delle persone reali sono dati personali.** Per uno studio B che importa interviste vere (step 6) o vendite reali (step 8) servono: base giuridica, informativa, minimizzazione, accordo sul trattamento (art. 28 GDPR) con Prolific e con i fornitori LLM, registro dei trattamenti. Prolific fornisce il reclutamento ma restiamo responsabili di ciò che raccogliamo. Dettagli in DAT-02 (#36).
- **Dati in UE.** API e web su Railway/Vercel in UE (ADR 0001, 0005); l'embedding MiniLM gira in locale e tiene i testi sul nostro server (ADR 0003). Per i modelli: l'API diretta di **Anthropic non ha residenza UE** (inferenza globale o US-only, storage US; la via UE è Bedrock/Vertex); **OpenAI** offre EU data residency per clienti idonei con +10% sui modelli uscenti dal 5 marzo 2026 e richiede approvazione. Vanno scelte e documentate in MOT-01 (#7): DPA, sottoprocessori, retention (OpenAI/Anthropic fino a 30 giorni di default salvo ZDR approvato), trasferimenti extra-UE con SCC. Fonti: [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data), [OpenAI data residency](https://developers.openai.com/api/docs/guides/data-residency), [Anthropic — dove sono i server](https://privacy.claude.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers), [Anthropic data residency](https://platform.claude.com/docs/en/manage-claude/data-residency), consultate 16/12/2026.
- **Profili sintetici da Istat** (DAT-01): dati aggregati CC BY 4.0, con attribuzione; non sono dati personali. Se in futuro si generassero profili da dati reali (per esempio recensioni o interviste), la natura "sintetica" non basta a renderli anonimi: va valutato il rischio di re-identificazione (EDPB Guidelines 02/2026 sull'anonimizzazione, bozza in consultazione dal 7 luglio 2026; EDPS su synthetic data, aggiornato 8 dicembre 2026). Fonte: [EDPB Guidelines 02/2026](https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202602_anonymisation_v1_en_0.pdf), [EDPS Synthetic Data](https://www.edps.europa.eu/data-protection/technology-monitoring/techsonar/synthetic-data_en).
- **Licenze dataset** (dettaglio in DAT-02 #36):
  - **Istat:** CC BY 4.0, uso commerciale consentito con attribuzione ([note legali Istat](https://www.istat.it/it/note-legali)).
  - **Open Food Facts e Open Beauty Facts:** database ODbL, contenuti DbCL, immagini CC BY-SA: attribuzione e share-alike sui database adattati; obblighi da valutare prima della beta ([Open Food Facts — data](https://world.openfoodfacts.org/data), [Open Beauty Facts — data](https://world.openbeautyfacts.org/data)).
  - **Amazon Reviews 2023:** **nessuna licenza indicata** nella dataset card (controllata 16/12/2026): di default tutti i diritti riservati, non usare senza permesso. Collegato a DAT-02 ([dataset card](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)).
  - **M5 Walmart:** le regole della competizione Kaggle dicono "Competition Use, Academic, Non-Commercial Use"; il mirror Zenodo riporta CC BY 4.0. **Contraddizione**: finché non è chiarita, trattare come solo ricerca/non commerciale e non usarlo nel prodotto ([regole Kaggle](https://www.kaggle.com/competitions/m5-forecasting-accuracy/rules), [mirror Zenodo](https://zenodo.org/records/12636070)).
  - **Google Trends:** uso consentito con attribuzione ai sensi dei Google Terms of Service; l'API è in alpha solo su candidatura e lo scraping è vietato dai robots.txt. Non usare per rivendere dati grezzi ([Trends help](https://support.google.com/trends/answer/4365538), [Trends API alpha](https://developers.google.com/search/apis/trends)).
- **Obblighi AI Act.** Le regole di trasparenza dell'art. 50 si applicano dal **2 agosto 2026** (per sistemi già sul mercato, marcatura entro il 2 dicembre 2026): chi fornisce sistemi AI che generano testo sintetico deve marcare gli output in modo machine-readable e rilevabile; i deployer devono dichiarare deepfake e testi generati su temi di interesse pubblico senza revisione umana. Un tool B2B di test di prodotto **non sembra** ricadere nelle categorie ad alto rischio dell'Allegato III (biometria, infrastruttura critica, istruzione, lavoro, servizi essenziali, law enforcement, migrazione, giustizia); l'art. 50(2) sulla marcatura del testo sintetico e l'art. 50(1) sulla disclosure se il sistema interagisce con persone vanno però verificati con attenzione (es. output di commenti simulati mostrati all'utente, interviste AI a persone reali allo step 6). Da chiarire con un consulente in DAT-02 prima della beta; il report e l'interfaccia devono dire che i clienti sono simulati. Fonti: [AI Act Service Desk — art. 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), [Commissione UE — linee guida trasparenza](https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content), [FAQ Commissione](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act), [Allegato III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3), consultati 16/12/2026.

### 5.2 Rischio del metodo: i clienti simulati sono ottimisti e esagerano i segmenti

**Cosa dicono le prove:**
- la revisione di letteratura 2026 (Frontiers) trova che i rispondenti sintetici riproducono meglio i pattern aggregati che le risposte individuali, con risultati che variano tra modelli, prompt, popolazioni e procedure; li considera strumenti complementari, non sostituti ([scoping review, 11/12/2026](https://www.frontiersin.org/journals/research-metrics-and-analytics/articles/10.3389/frma.2026.1995393/full));
- Boelaert et al. (2025) documentano "machine bias": forte bias e poca varianza, che cambia da argomento ad argomento ([Sage, 2025](https://journals.sagepub.com/doi/10.1177/00491241251330582));
- Wilson (PNAS 2025) mostra che un rispondente sintetico può superare i controlli di qualità dei survey e persino inferire le ipotesi del ricercatore ([PNAS](https://www.pnas.org/doi/full/10.1073/pnas.2518075122));
- Ipsos stessa dice di usare i synthetic data per esplorare e validare con persone reali i momenti chiave: la validazione 50 reali + 150 sintetici replica 200 reali, ma è un approccio ibrido HI+AI, non solo sintetico ([Ipsos, 9/10/2025](http://www.ipsos.com/it-it/ottimizzare-test-prodotto-synthetic-data)).

**Come lo comunichiamo a chi paga:**
1. Niente percentuali senza intervallo e indice di affidabilità (regola 5 dell'architettura); il report dice sempre che i clienti simulati sono **più ottimisti** delle persone vere e **esagerano le differenze tra segmenti**.
2. Il report contiene sezione fissa **"Come leggere questi numeri"** e **"Metodo e limiti"** (REP-01 #43), con seed, modello, versione prompt, data, e una frase chiara: "stima di rischio, non previsione di vendite".
3. **Prima dei numeri grezzi** mostrare la versione calibrata con risposte vere quando disponibili, affiancata (CAL-01 #44); con poche risposte l'intervallo si allarga, non si stringe.
4. Chi compra lo studio simulato da 390 € sa che il livello da 1.490 € esiste e serve a ridurre il rischio; non nascondere il limite dietro un numero unico. Non vendere "certezza" né garantire risultati.
5. Finché VAL-02/VAL-03 non danno risultati, nei materiali commerciali non dichiarare un'accuratezza: scrivere "in validazione".

## 6. Proposte

### 6.1 Criteri della settimana 10: sono misurabili?

No, oggi sono ambigui. Proposta di definizione operativa, con chi misura, quando e dove.

| Criterio originale | Problema | Definizione misurabile proposta | Chi misura | Quando / dove |
|---|---|---|---|---|
| **Almeno 5 studi pagati** | Non dice cosa è "pagato" (fattura? caparra? rimborso?), quali prezzi contano, se contano clienti diversi, e convive con due listini (290/490 vs 390/1490 €) | **≥ 5 aziende distinte** con almeno un incasso ricevuto e non rimborsato per uno studio B, **≥ 290 €** per studio; contare separatamente studi simulati e studi con 20 interviste. Fatture/incassi restano fuori dal repo; nel repo solo il conteggio aggregato | Owner GTM-01 (#45) / Lorenzo | Fine settimana 10, in `docs/strategia/primi-clienti.md` (solo aggregati) e verbale DEC-01 (#38) |
| **Almeno 7 classifiche su 10 coincidenti** | VAL-01 ha preparato **7 prodotti**, quindi le coppie sono 21, non 10; inoltre ci sono due fonti (segnali di mercato e persone della rete) e il criterio non dice quale | **Pre-registrare prima di guardare i risultati**: coincidenza = percentuale di coppie di prodotti in cui l'ordine simulato coincide con la fonte. Soglia: **≥ 70% delle coppie** (15 su 21 con 7 prodotti, equivalente a 7 su 10 con 5 prodotti). Riportare **separatamente** segnali di mercato e persone reali; la soglia va superata almeno sulla fonte primaria scelta in VAL-02 (#27) prima di decidere | Owner VAL-02 (#27), con il confronto previsto da VAL-01/VAL-02 | Stesso metodo registrato in VAL-02 prima della run; risultati in `data/validazione/`; decisione in DEC-01 |
| **Le agenzie comprano più dei brand → panel via API** | "Più" non dice se per numero di studi, ricavi o contatti | **≥ 2 agenzie paganti** e **ricavi da agenzie > 50% dei ricavi da studi pagati** nella finestra settimane 6–10 | Owner GTM-01 / Lorenzo | Fine settimana 10, registro aggregato GTM-01 |
| **Meno di 2 studi pagati → rivedere target o prezzo** | Manca il caso 2–4 studi; "rivedere" non dice cosa si ferma | **< 2 aziende paganti**: nessuno sviluppo self-service; fermarsi e rivedere il verticale o il prezzo con 3 conversazioni mirate, poi nuova decisione in DEC-01. **2–4 aziende paganti**: non basta per il self-service; continuare B solo se il criterio classifiche è superato e almeno 3 dei 10 brand dello studio gratuito danno vendite reali; altrimenti rivedere target/prezzo | Lorenzo e team | Fine settimana 10, DEC-01 (#38) |
| **Meno di 5 classifiche su 10 coincidenti → fermarsi** | Precedenza rispetto agli studi pagati non chiara | **< 70% di coincidenze sulla fonte primaria** (o < 5/10 con 5 prodotti): fermare la costruzione del self-service e non dichiarare accuratezza; decidere in DEC-01 se correggere il motore o fermare il progetto. Se anche gli studi pagati sono ≥ 5, non si passa comunque al self-service | Owner VAL-02, decisione Lorenzo | Fine settimana 10, DEC-01 |

In più: **checkpoint ogni venerdì** durante le settimane 6–10 (5 righe nel canale: contatti, studi pagati, dati reali, classifiche) e **una decisione scritta in DEC-01 (#38)** a fine settimana 10. Le soglie si fissano ora, prima di vedere i risultati.

### 6.2 Proposta di modifiche al backlog (da approvare)

**Esito:** Lorenzo ha approvato la lista e ha aggiornato il backlog il 16/12/2026 (tra cui VAL-04 #60, DAT-03 #61, DAT-02 chiusa con #59, GTM-01 #45, VAL-02 #27, VAL-03 #32, DEC-01 #38, MOT-06 #24, DEMO-01 #35, note su MOT-01 #7 e REP-01 #43, criteri di #41). Sotto resta la proposta originale.

**Aggiungere**
1. **VAL-04 · Provare il panel Prolific italiano e il costo reale di 20 interviste** — Sprint 3, P1, ricerca, S/M. Verificare con un account Prolific: partecipanti italiani disponibili per età/lingua, tempo di riempimento, qualità delle risposte in italiano, costo reale di 20 interviste da 15 minuti e DPA. Output: un test su 3–5 persone e una tabella costi aggiornata. Serve a fondare il livello da 1.490 € di B.

**Modificare**
2. **#36 DAT-02** — da Sprint 4 a **Sprint 3**, da P2 a **P1**; aggiungere alla descrizione: obblighi AI Act art. 50 (marcatura/disclosure testo sintetico, verifica Allegato III e non-alto-rischio), DPA e residenza UE dei provider LLM, DPA e consenso Prolific, nota su M5 (contraddizione Kaggle/Zenodo) e Amazon Reviews senza licenza. Serve **prima** di raccogliere dati di clienti reali e interviste vere.
3. **#45 GTM-01** — mantenere Sprint 3; criteri dei 50 brand coerenti con il verticale scelto (prima **beauty**, poi food), aggiungere al messaggio e alla proposta "cosa riceve il cliente" (report PDF + call + CSV, nessuna garanzia di vendite), chiarire il listino prima di ogni contatto (390/1.490 € contro 290/490 €) e aggiornare la tabella avanzamento con i numeri che servono al criterio "agenzie più dei brand". **Le 8 conversazioni sul problema passano qui** (5 brand + 3 agenzie), con i materiali già pronti in `docs/strategia/conversazioni/`; non bloccano più STR-01.
4. **#27 VAL-02, #32 VAL-03, #38 DEC-01** — aggiungere il criterio di misurazione pre-registrato della sezione 6.1 (percentuale di coppie coincidenti ≥ 70% con 7 prodotti, fonti separate, caso 2–4 studi pagati, agenzie ≥ 2 e > 50% ricavi), chi misura e quando.
5. **#24 MOT-06** — da P1 a **P0**, resta in Sprint 3: il costo per run serve prima di quotare studi B. Anche **#7 MOT-01** (Sprint 1, ancora aperto) va chiuso entro lo Sprint 2: senza il livello `llm/` con costo per run le stime del punto 2.3 restano ipotesi.
6. **#35 DEMO-01** — da "2 food, 1 beauty" a **2 beauty, 1 food**, coerente con il verticale beauty scelto e con i 7 prodotti skincare di VAL-01.
7. **#43 REP-01** — valutare il passaggio a **P0** e/o anticipare al Sprint 3 se si consegnano studi pagati prima dello Sprint 4: il report PDF è il consegnabile principale di B. Se le dipendenze (#28) non lo permettono, in Sprint 3 si consegna un report manuale concordato con il cliente e REP-01 resta dov'è.

**Spostare di sprint**
8. **#41 STR-01** — con la sostituzione delle conversazioni con la ricerca desk ponderata (approvata da Lorenzo il 16/12/2026), resta il pitch di 2 minuti + domande al team e la registrazione della decisione nell'ADR; il criterio "8 conversazioni" è spostato a GTM-01 (#45).

**Togliere**
9. Nessuna issue da togliere: non ho trovato task del backlog da eliminare. Le proposte che riducono il perimetro (verticale beauty, focus B) sono già nelle modifiche sopra. Se il team approva di vendere solo studi simulati nei primi contatti, il livello Prolific può slittare, ma VAL-04 resta utile a basso costo.

---

### Fonti consultate

Tutte le fonti sono linkate nelle tabelle e in [`ricerca-desk-ponderata.md`](ricerca-desk-ponderata.md), dove sono divise tra **fonti 100% verificabili** e **fonti non 100% verificabili / parziali**, con i **dati mancanti** elencati senza stime nostre. Data di consultazione: **16 dicembre 2026**. I materiali per le conversazioni (ora in GTM-01 #45) sono in `docs/strategia/conversazioni/`. La decisione accettata è in `docs/decisions/0007-verticale-e-modello-di-partenza.md`; il pitch di 2 minuti è in `docs/strategia/pitch-2-min.md`.
