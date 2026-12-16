# 0006 · Verticale e modello di partenza della direzione

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo e team, dopo la presentazione di 30 minuti di STR-01 (#41)

## Contesto
Il prototipo in 8 step è già in costruzione. La direzione viene da due documenti del 4 novembre 2026 e non è ancora stata verificata con clienti veri né con fonti aggiornate. STR-01 ha verificato i numeri sul mercato italiano, confrontato A (app Shopify), B (studi a pagamento) e C (panel/API per team tech), aggiornato i concorrenti e preparato le conversazioni. Stato delle conversazioni al 16 dicembre 2026: **0 su 8**. La review completa con fonti e stime è in `docs/strategia/review-direzione.md`.

Vincoli: tutto online, nessuna visita in azienda, budget quasi zero, team variabile, dati in UE.

## Opzioni considerate

**Verticale**
1. **Beauty/cosmetica come primo verticale**, food & beverage come secondo da testare nelle conversazioni.
2. Food & beverage come primo verticale, beauty secondo.
3. Entrambi i verticali insieme.
4. Agenzie come primo cliente (panel italiano via API/MCP).

**Modello di ricavo**
- **A — App Shopify** (49 / 149 / 399 € al mese): campo affollato (SimGym dentro Shopify, Prediko da 49 $/mese, Swap/DontGuess/firstsale su funzioni vicine), richiede self-service, pagamenti e marketing continuativo.
- **B — Studi a pagamento** (390 € simulato, 1.490 € con 20 interviste vere; il documento cita anche 290/490 €, listino da chiarire): incassa subito, crea dati di calibrazione e vendite reali, ed è coerente con il percorso 1–8 del prototipo.
- **C — Panel/API per team tech in inglese** (79 / 249 € al mese): concorrenti molto finanziati (Simile, Aaru, Listen Labs acquisita da Salesforce) e vendita in inglese.

## Decisione
**Proposta:** partire dalla **soluzione B (studi a pagamento)** con il **beauty/cosmetica come primo verticale** e il **food & beverage come secondo verticale** da testare nelle conversazioni; tenere le **agenzie** come canale da provare con 3 conversazioni e 5 contatti (GTM-01 #45), non come primo cliente. Non costruire ora A né C; il prototipo in 8 step resta la spina dorsale di B.

Motivi del verticale beauty:
- è il settore con la maggiore incidenza di e-commerce tra quelli misurati (35,3% delle aziende del settore secondo Netcomm-Cribis 2026) e il fatturato 2025 è 18 mld €;
- lanci frequenti di prodotti, varianti, confezioni e prezzi: è il caso d'uso giusto per testare prima di produrre;
- tessuto di PMI raggiungibile online e dati pubblici (recensioni, schede prodotto) disponibili a costo basso;
- il food ha più imprese (57.546 attive a fine 2025) ma è fatto soprattutto di microimprese e il canale online pesa meno; resta il secondo verticale da testare.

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
  - dopo le 8 conversazioni (5 brand + 3 agenzie): se il problema non esiste o il prezzo non regge, cambiare verticale o modello prima di proseguire;
  - alla settimana 10 con i criteri di DEC-01 (#38): ≥ 5 studi pagati e ≥ 70% di coppie classificate coerenti sulla fonte primaria → continuare B e iniziare il self-service; agenzie ≥ 2 e > 50% dei ricavi → valutare il panel via API; < 2 studi pagati → rivedere target o prezzo; < 70% di coerenza → fermarsi;
  - se il costo reale dei modelli supera 5 € a test (criterio di DEC-01).
