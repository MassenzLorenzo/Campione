# 0007 · Verticale e modello di partenza della direzione

- **Data:** 2026-12-16
- **Stato:** accettata (16/12/2026)
- **Chi decide:** Lorenzo (approvazione delle scelte di STR-01 il 16/12/2026), presentate al team con il pitch di 2 minuti + domande (al posto della presentazione di 30 minuti, approvata da Lorenzo)

## Contesto
Il prototipo in 8 step è già in costruzione. La direzione viene da due documenti del 4 novembre 2026 e non è ancora stata verificata con clienti veri né con fonti aggiornate. STR-01 ha verificato i numeri sul mercato italiano, confrontato A (app Shopify), B (studi a pagamento) e C (panel/API per team tech), aggiornato i concorrenti e preparato le conversazioni. Con decisione approvata da Lorenzo il 16/12/2026, le 8 conversazioni non bloccano STR-01 e passano a GTM-01 (#45); al loro posto c'è la **ricerca desk ponderata** in `docs/strategia/ricerca-desk-ponderata.md` (fonti 100% verificabili separate dalle non verificabili, nessuna stima nostra sui dati mancanti). La review completa è in `docs/strategia/review-direzione.md`.

**Esito della ricerca desk ponderata:** beauty 82/100, food 78/100 con i pesi di base (mercato 25, online 25, lancio 15, spazio competitivo 15, dati 10, raggiungibilità 10). Il margine è di 4 punti e non è robusto: con il mercato al 35% e l'online al 15% il food passa a 82 e il beauty scende a 80. Confidenza **media-bassa**. Non è evidenza da clienti: non dimostra che i brand abbiano il problema né che paghino.

Vincoli: tutto online, nessuna visita in azienda, budget quasi zero, team variabile, dati in UE.

## Opzioni considerate

**Verticale**
1. **Beauty/cosmetica come primo verticale**, food & beverage come secondo.
2. Food & beverage come primo verticale, beauty secondo.
3. Entrambi i verticali insieme.
4. Agenzie come primo cliente (panel italiano via API/MCP).

**Modello di ricavo**
- **A — App Shopify** (49 / 149 / 399 € al mese): campo affollato (SimGym dentro Shopify, Prediko da 49 $/mese, Swap/DontGuess/firstsale su funzioni vicine), richiede self-service, pagamenti e marketing continuativo.
- **B — Studi a pagamento** (390 € simulato, 1.490 € con 20 interviste vere; il documento cita anche 290/490 €, listino da chiarire): incassa subito, crea dati di calibrazione e vendite reali, ed è coerente con il percorso 1–8 del prototipo.
- **C — Panel/API per team tech in inglese** (79 / 249 € al mese): concorrenti molto finanziati (Simile, Aaru, Listen Labs acquisita da Salesforce) e vendita in inglese.

## Decisione
**Accettata il 16/12/2026:** partire dalla **soluzione B (studi a pagamento)** con il **beauty/cosmetica come primo verticale** e il **food & beverage come secondo verticale**; tenere le **agenzie** come canale da provare con 3 contatti e 5 contatti commerciali (GTM-01 #45), non come primo cliente. Non costruire ora A né C; il prototipo in 8 step resta la spina dorsale di B.

Motivi del verticale beauty (dalla ricerca desk ponderata, confidenza media-bassa):
- è il settore con la maggiore incidenza di e-commerce tra quelli misurati (35,3% delle aziende del settore secondo Netcomm-Cribis 2026), fatturato 2025 18 mld € (+2,5%), consumi digitali +11,2% nel 2025 contro +2,3% dei canali tradizionali;
- lanci documentati e continui (295 lanci con claim UV nel 2024 = 7,7% del totale; 2.622 lanci naturali nel 2023 = 63,9%), anche se il totale dei lanci non è pubblicato;
- manifattura cosmetica con 24 addetti medi per impresa (Eurostat 2024) e 5.000 imprese nel perimetro Cosmetica Italia, più raggiungibile di un tessuto frammentato; banche dati prodotto aperte (Open Beauty Facts, ODbL);
- il food vince su dimensione del mercato (industria 204 mld € nel 2025, fonte CREA) e nuovi prodotti (11.343 nel paniere GS1 nel 2024), con 57.546 imprese attive ma 40,6% ditte individuali e canale online meno documentato; resta il secondo verticale. Se il peso del mercato sale a 35 e quello dell'online scende a 15, il food supera il beauty 82 a 80: la scelta non è robusta.

Cosa riceve concretamente chi compra uno studio B:
- **Report PDF** (REP-01 #43) con prodotto, target, fascia di prezzo, "Lo compreresti?", margini, verdetto e scenari; ogni percentuale con intervallo e indice di affidabilità; sezioni "Come leggere questi numeri" e "Metodo e limiti";
- **una call di 30–45 minuti** per leggere il report;
- **file CSV** dei dati della run e delle risposte vere (step 6);
- al livello da 1.490 €, **20 interviste vere** importate allo step 6 e confrontate con i simulati.

Consegna in 5–10 giorni lavorativi (ipotesi da confermare con i primi clienti). Nessuna garanzia di vendite: è una stima del rischio.

## Conseguenze
- Il backlog si adegua: GTM-01 (#45) cerca prima brand beauty; DEMO-01 (#35) prepara 2 prodotti beauty e 1 food; DAT-02 (#36) sale a Sprint 3/P1 per privacy, AI Act e licenze prima di raccogliere dati reali; MOT-06 (#24) sale a P0 per conoscere il costo per studio prima di quotare.
- I clienti simulati restano più ottimisti delle persone vere ed esagerano le differenze tra segmenti: ogni report lo dice, e il livello con interviste vere è la risposta al rischio. Finché VAL-02/VAL-03 non danno risultati, non si dichiara accuratezza nei materiali commerciali.
- Costi vivi stimati per studio: modelli < 1 € con un modello economico (ipotesi, da misurare con MOT-01/MOT-06), Prolific circa 53–80 € per 20 interviste da 15 minuti (listino ufficiale, costo reale da verificare). Il margine regge i prezzi; il rischio è il tempo del team e l'acquisizione clienti.
- Il listino va chiuso in GTM-01 prima del primo contatto: il documento di contesto contiene due prezzi incoerenti (390/1.490 € e 290/490 €).
- **Da rivedere quando:**
  - con i primi contatti commerciali di GTM-01 (#45): le prime conversazioni con brand/agenzie (5 brand + 3 agenzie) sono la verifica che l'evidenza desk non può dare; se il problema non esiste o il prezzo non regge, cambiare verticale o modello prima di proseguire;
  - alla settimana 10 con i criteri di DEC-01 (#38): ≥ 5 studi pagati e ≥ 70% di coppie classificate coerenti sulla fonte primaria → continuare B e iniziare il self-service; agenzie ≥ 2 e > 50% dei ricavi → valutare il panel via API; < 2 studi pagati → rivedere target o prezzo; < 70% di coerenza → fermarsi;
  - se il costo reale dei modelli supera 5 € a test (criterio di DEC-01).
