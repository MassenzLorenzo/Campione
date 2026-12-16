# Prolific: disponibilità, costo reale e prova pilota (VAL-04)

**Task:** VAL-04 (#60) · **Aggiornato:** 16 dicembre 2026 · **Serve a:** fondare il livello da 1.490 € dello studio B (20 interviste a persone vere, ADR 0007) e lo step 6 "Persone vere".

**Stato:** la parte che si fa senza account è pronta: calcolo dal listino, filtri, traccia della prova, domande sull'accordo sui dati. **I dati reali mancano**, perché servono un account Prolific da azienda e una prova pagata con 3–5 persone: vanno compilate le sezioni con "Da compilare".

**Fonti:** le pagine di Prolific non si aprono dalla rete di questo ambiente. Quello che segue viene dai **risultati di ricerca web** che riassumono quelle pagine, non dalla lettura diretta. Per questo ogni punto è **da verificare** sulla pagina citata o nell'account. Nessun numero è inventato: dove manca, è scritto.

## 1. Costo

### 1.1 Dal listino (ricerca web, 16/12/2026, da verificare)

- **Commissione della piattaforma:** "di solito" **42,8%** sopra il compenso ai partecipanti per le aziende, 33,3% per accademici e non profit. La commissione si aggiunge, il partecipante riceve tutto il compenso ([prezzi](https://researcher-help.prolific.com/en/articles/445239-what-is-your-pricing), [calcolatore](https://www.prolific.com/calculator)).
- **Compenso:** minimo obbligatorio **6 £ / 8 $ l'ora**, raccomandato **9 £ / 12 $ l'ora**. I bonus non contano per arrivare al minimo ([scegliere il compenso](https://researcher-help.prolific.com/en/articles/445266-deciding-on-a-reward)).
- **Non trovato nelle fonti:** IVA sulla commissione per un'azienda italiana e costo dei filtri (screener). La review della direzione (§2.3) riporta un minimo di 0,14 $ per ogni screener scartato: da verificare.

### 1.2 Calcolo (compenso × durata × 1,42857)

| Scenario | Compenso minimo (8 $/h) | Compenso raccomandato (12 $/h) |
|---|---:|---:|
| Prova pilota: 3 persone × 10 min | 5,71 $ | 8,57 $ |
| Prova pilota: 5 persone × 10 min | 9,52 $ | 14,29 $ |
| Studio: 15 persone × 15 min | 42,86 $ | 64,29 $ |
| **Studio: 20 persone × 15 min** | **57,14 $** | **85,71 $** |

Il conteggio da 20 coincide con `review-direzione.md` §2.3. Il caso da 15 c'è perché `flusso-utente.md` lascia aperto "15 o 20" persone per test. Sono importi in dollari, **IVA e cambio esclusi**.

**Proposta:** pagare il compenso raccomandato (12 $/h). Con il minimo si rischiano risposte più frettolose, ma è un'ipotesi da controllare nella prova, non un dato.

### 1.3 Costo reale (da compilare dopo la prova)

| Voce | Valore | Fonte e data |
|---|---|---|
| Valuta dell'account (£, $, €) | Da compilare | Pannello Prolific |
| Commissione applicata all'account aziendale | Da compilare | Riepilogo prima della pubblicazione |
| IVA sulla commissione | Da compilare | Fattura della prova |
| Costo dei filtri usati | Da compilare | Riepilogo prima della pubblicazione |
| Totale pagato per la prova (N persone × minuti) | Da compilare | Fattura della prova |
| **Costo reale stimato di 20 interviste da 15 minuti** | Da compilare: (totale prova ÷ persone) × (15 ÷ minuti della prova) × 20 | Calcolo sui dati della fattura |

## 2. Partecipanti italiani

### 2.1 Cosa si sa senza account

| Dato | Valore | Fonte | Stato |
|---|---|---|---|
| Italia tra i paesi supportati | Sì | [Chi sono i partecipanti](https://researcher-help.prolific.com/en/articles/445224-who-are-the-participants-on-prolific) | Da verificare (ricerca web) |
| Ordine di grandezza | Nel 2024 Prolific indicava l'Italia tra i paesi con oltre 1.000 partecipanti | [Aggiornamento prodotto di Prolific](https://www.prolific.com/resources/what-new-expand-your-research-with-the-prolific-partner-marketplace-greater-geographic-reach-and-more), maggio 2024 | Da verificare, dato vecchio |
| Attivi negli ultimi 90 giorni | 5.322 (1,9% del totale) | [Prolific Tea](https://prolifictea.com/stats), 14/12/2026, già in `ricerca-desk-ponderata.md` | Tracker non ufficiale |

Nessuna di queste fonti dice quanti partecipanti italiani restano **con i filtri** che useremo. Prolific rimanda al suo **Audience Checker**, che si usa con l'account.

### 2.2 Filtri da usare

I nomi esatti dei filtri vanno letti nel pannello; questi sono i criteri.

| Criterio | Valore | Perché |
|---|---|---|
| Paese di residenza | Italia | Il panel simulato è costruito sulla popolazione italiana |
| Lingua | Italiano come prima lingua o fluente | Domande e risposte sono in italiano |
| Età | 18 anni o più, con le fasce del target del test | Stesse fasce dello step 2 |
| Sesso | Solo se il target del test lo limita | Stesso criterio dello step 2 |
| Uso della categoria | Per beauty: compra creme viso almeno qualche volta all'anno (come la domanda 3 di `data/validazione/questionario.md`) | Escludere chi non compra la categoria. **Da decidere** se farlo con un filtro di Prolific o con una domanda all'inizio del questionario |

### 2.3 Disponibilità reale (da compilare con l'Audience Checker)

| Filtri | Partecipanti disponibili | Data |
|---|---:|---|
| Italia | Da compilare | |
| Italia + italiano | Da compilare | |
| Italia + italiano + 25–54 anni | Da compilare | |
| Italia + italiano + 25–54 anni + donne | Da compilare | |

**Soglia proposta:** se una combinazione usata davvero ha meno di 20 × 10 = 200 partecipanti disponibili, riempire 20 interviste può richiedere giorni. È un'ipotesi da confermare con i tempi della prova (§3.3).

## 3. Prova pilota (3–5 persone)

### 3.1 Prodotto e strumento

- **Prodotto:** `data/validazione/prodotti/prodotto-01.json` (crema viso, beauty), con il testo identico a quello dato al motore e senza immagine, come in VAL-01.
- **Strumento del questionario:** **da decidere**. Deve avere un accordo sui dati (DPA) e non raccogliere email (§4). Google Form è già usato in VAL-01, ma va verificato che con l'account usato ci sia un DPA.
- **Durata attesa:** circa 10 minuti, da misurare. Si dichiara 10 minuti su Prolific e si paga a 12 $/h.

### 3.2 Traccia

Riprende le domande di `data/validazione/questionario.md`, per un prodotto solo, più una domanda sul prezzo per lo step 3.

1. Informativa e consenso: testo in `docs/licenze-e-privacy.md` §6.2. Senza consenso il questionario finisce.
2. Età, zona d'Italia, quanto spesso compra creme viso: domande 1–3 di VAL-01.
3. Scheda del prodotto.
4. **«Cosa ne pensi di "[nome]"? Lo compreresti? Perché sì o perché no?»** Risposta libera, almeno 20 caratteri.
5. **«Quanto è probabile che tu compri "[nome]"?»** Da 1 · Sicuramente no a 5 · Sicuramente sì.
6. **«A [prezzo] € lo compreresti?»** Da 1 a 5, ripetuta per 3 prezzi in ordine casuale: 7,90 €, 9,10 €, 11,90 € (proposta, da decidere).
7. Domanda di attenzione: «Per questa domanda scegli "Non so"».
8. «Conoscevi già "[nome]"?», domanda c di VAL-01.
9. Fine: rimando a Prolific per il pagamento.

### 3.3 Cosa misurare (da compilare, solo dati anonimi)

| Misura | Persona 1 | Persona 2 | Persona 3 | Persona 4 | Persona 5 |
|---|---|---|---|---|---|
| Minuti per completare | | | | | |
| Lunghezza del commento (caratteri) | | | | | |
| Commento in italiano corretto e pertinente (sì/no) | | | | | |
| Commento che sembra scritto da un'AI (sì/no/forse) | | | | | |
| Domanda di attenzione superata (sì/no) | | | | | |
| Ore tra pubblicazione e risposta | | | | | |

Si annotano anche le persone che hanno abbandonato o restituito lo studio. Nel repo vanno **solo** questi numeri e giudizi: niente codici Prolific, niente testo dei commenti (il repo è pubblico).

## 4. Accordo sui dati (DPA) e privacy

Si aggiunge a `docs/licenze-e-privacy.md` §5. Da verificare, perché viene da risultati di ricerca web che riassumono le pagine di Prolific ([protezione dei dati](https://researcher-help.prolific.com/en/articles/445118-data-protection-and-privacy), [informazioni per fornitori](https://researcher-help.prolific.com/en/articles/445120-prolific-supplier-vendor-information)):

- Prolific si dichiara **titolare** dei dati degli account, sia dei partecipanti sia dei ricercatori. Non ospita gli studi e **non tratta dati per conto dei ricercatori**: per questo, secondo Prolific, non serve un DPA ai sensi dell'art. 28.
- **Eccezione:** uno strumento in beta per sondaggi brevi dentro la piattaforma, dove Prolific tratta le risposte per conto del ricercatore, con condizioni beta che includono l'art. 28.
- Il **ricercatore è titolare** dei dati che raccoglie: informativa ai partecipanti e trasferimenti fuori UE sono a suo carico.
- I dati degli utenti risultano su server Google Cloud **in Belgio**.

**Conseguenze, da confermare:**
- con un questionario su uno strumento esterno, il DPA che conta è quello dello **strumento del questionario**, non di Prolific: va scelto uno strumento con DPA e server in UE (§3.1);
- resta da decidere chi è titolare delle risposte, Campione o il cliente (§5 di `licenze-e-privacy.md`);
- il codice Prolific si sostituisce con un numero prima dell'import nello step 6 (già deciso in `licenze-e-privacy.md` §5).

**Domande da fare a Prolific**, se le pagine non bastano:
1. Per un'azienda in UE con questionario esterno, confermate che non serve un DPA?
2. Quali dati riceviamo per ogni partecipante, oltre al codice Prolific?
3. Applicate l'IVA alla commissione per un'azienda italiana con partita IVA?
4. Lo strumento in beta per sondaggi brevi è disponibile e a quali condizioni?

## 5. Cosa resta da fare (con l'account)

- [ ] Account Prolific da azienda; leggere le pagine citate nei §1 e §4 e togliere "da verificare" dove confermato.
- [ ] Scegliere lo strumento del questionario, con DPA e server in UE.
- [ ] Compilare la tabella del §2.3 con l'Audience Checker.
- [ ] Prova pilota su 3–5 persone; compilare i §1.3 e §3.3.
- [ ] Aggiornare la tabella dei costi in `review-direzione.md` §2.3 con il costo reale.
- [ ] Se Prolific non regge (pochi partecipanti con i filtri, risposte di bassa qualità o tempi troppo lunghi), cercare un panel alternativo: oggi non ne abbiamo valutati.
