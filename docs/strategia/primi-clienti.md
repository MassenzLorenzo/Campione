# Primi clienti (GTM-01)

**Task:** GTM-01 (#45) · **Aggiornato:** 16 dicembre 2026 · **Base:** ADR 0007 (beauty primo verticale, food secondo, modello B), `review-direzione.md`, materiali in `conversazioni/`.

Obiettivo del piano a 10 settimane (`docs/contesto-progetto.md`, settimane 3–6): lista di 50 brand, uno **studio gratis a 10 di loro in cambio delle vendite reali**, presentazione del panel a **5 agenzie**. In più, da STR-01: **8 conversazioni sul problema** (5 brand e 3 agenzie).

**Regole del documento**
- Nel repo solo criteri, messaggi e **numeri aggregati**. Lista dei brand, nomi, email, telefoni e appunti con nomi stanno in un documento privato del team, fuori da GitHub.
- Nessun numero di mercato nuovo: quelli che servono vengono da `review-direzione.md`, con le sue fonti.
- Legenda: **deciso** · **proposta** (da approvare) · **da decidere** · **da verificare**.

## 1. Listino: da chiudere prima del primo contatto

Il documento di contesto ha due listini incoerenti (ADR 0007): **390 / 1.490 €** (tabella del modello B) e **290 / 490 €** (prossimi passi, "es.").

| | 390 € / 1.490 € | 290 € / 490 € |
|---|---|---|
| Cosa comprende | 390 € solo simulato; 1.490 € con 20 interviste vere | Non definito: il documento dà i due prezzi solo come esempio di test |
| Costi vivi stimati (review-direzione §2.3) | Modelli < 1 €; Prolific ~53–80 € per 20 interviste: margine lordo ~389 € e ~1.410 € prima del tempo del team | A 490 € con 20 interviste, margine ~410 € prima del tempo del team: meno di un terzo di quello a 1.490 €. Il tempo del team per studio non è misurato |
| Criterio DEC-01 (≥ 290 € per studio) | Soddisfatto | Soddisfatto al limite |
| Già usato in | ADR 0007, pitch STR-01, review-direzione | Solo nel piano a 10 settimane |

**Proposta (da decidere da Lorenzo):**
- **listino 390 € (simulato) / 1.490 € (con 20 interviste vere)**, coerente con ADR 0007 e con i costi stimati;
- per misurare quanto il prezzo frena, **prezzo di lancio 290 € per lo studio simulato** ai primi 5 clienti paganti, dichiarato come prezzo di lancio;
- i 10 studi gratis (§4) non entrano nel conteggio degli studi pagati di DEC-01.

Fino alla decisione, **nessun messaggio con prezzi parte**.

## 2. Criteri per scegliere i 50 brand

Ordine (ADR 0007): **prima beauty**, poi food. Proposta di ripartizione: 35 beauty e 15 food (**da decidere**).

| Criterio | Perché | Come si controlla |
|---|---|---|
| Brand italiano con marchio proprio, beauty (skincare, corpo, capelli, make-up) o food confezionato | Verticale deciso; serve chi decide prezzo e lancio | Sito, pagina "chi siamo" |
| Vende online con un negozio proprio (Shopify o simile), anche se ha anche negozi fisici | Ciclo con le vendite reali (step 8) e target del contesto | Sito; per Shopify, i segni tecnici del negozio. Le stime di terze parti sui negozi Shopify italiani vanno da circa 35.000 a 87.000 (review-direzione §1.3) |
| Ha lanciato almeno un prodotto nuovo negli ultimi 12 mesi | Il problema è "lanciare senza sapere se venderà" | Sezione novità, blog, social |
| Piccolo o medio: chi decide è raggiungibile (titolare, marketing, prodotto) | Budget zero, niente uffici acquisti | Dimensione dichiarata o stimata dal sito, solo come fascia |
| Un canale di contatto che il brand offre per proposte commerciali o collaborazioni | Regole sul contatto (§3) | Pagina contatti, modulo "collaborazioni" o "fornitori" |
| Esclusi: grandi gruppi, marchi di catene della distribuzione, brand esteri | Ciclo di decisione lungo o fuori target | — |

Nella lista privata, per ogni brand: settore, canale, data dell'ultimo lancio, canale di contatto, stato. Nel repo va solo il conteggio (§6).

## 3. Come contattare senza fare spam

**Da verificare con un consulente prima del primo invio.** Le linee guida del Garante sono la fonte primaria; il resto viene da articoli e sintesi di consulenti letti tramite ricerca web, non dai provvedimenti originali.
- Per le email promozionali serve il **consenso preventivo** di chi le riceve. Il "soft spam" senza consenso vale solo verso chi è già cliente, per prodotti analoghi ([Garante, Linee guida su attività promozionale e spam, 4 luglio 2013, doc. web 2542348](https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/2542348)).
- Il Garante ha ritenuto illecito proporre servizi con i **messaggi di LinkedIn** a chi non aveva dato il consenso: conta lo scopo del messaggio, non le impostazioni del profilo (provvedimento del 2021 su un'agenzia immobiliare, riportato da [Cybersecurity360](https://www.cybersecurity360.it/legal/privacy-dati-personali/uso-di-linkedin-per-contatti-commerciali-non-si-puo-fare-senza-consenso-lo-dice-il-garante/) e [Diritto.it](https://www.diritto.it/linvio-di-messaggi-promozionali-tramite-linkedin-viola-la-normativa-privacy-in-quanto-esula-dalle-finalita-del-social-network/); testo del provvedimento **da verificare**).
- Sulle email **generiche aziendali** (tipo info@) senza consenso le fonti secondarie non concordano: c'è chi le ammette con il legittimo interesse e chi lo esclude perché l'art. 130 è norma speciale ([sintesi di un consulente](https://privacy-legale.it/risorse/cold-email-b2b-marketing-sanzioni-garante)). Nel dubbio non le usiamo per proposte commerciali.

**Proposta di regole per il team:**
1. **Richiesta di conversazione, non di vendita.** Il primo messaggio chiede 20–30 minuti per capire come il brand lancia i prodotti, senza offerte né prezzi (traccia in `conversazioni/traccia-domande.md`). Va mandato solo dai canali che il brand mette a disposizione (modulo contatti, indirizzo indicato per collaborazioni o fornitori). **Da verificare** che basti.
2. **Rete personale e presentazioni**: chiedere a conoscenti che lavorano nel settore di presentarci. È il canale meno rischioso e il più efficace.
3. **Contatti in entrata**: pagina pubblica "candidati per uno studio gratis" con consenso esplicito, condivisa in post pubblici, gruppi di settore ed eventi.
4. **Proposte commerciali** (studio gratis o a pagamento) solo a chi ha risposto o ha chiesto di saperne di più.
5. Nessuna lista comprata, nessun indirizzo nominativo trovato online, nessun invio automatico in massa. Ogni messaggio dice chi siamo e come non ricevere altro.

## 4. Messaggi

I testi tra parentesi quadre si compilano. Nessun messaggio promette vendite o accuratezza: finché VAL-02 e VAL-03 non danno risultati, non si dichiara accuratezza (ADR 0007).

### 4.1 Primo contatto con un brand: richiesta di conversazione

> **Oggetto:** Domanda su come lanciate i nuovi prodotti
>
> Buongiorno,
> sono [nome], del gruppo che sta sviluppando Campione, un progetto per aiutare i brand italiani a decidere se e a che prezzo lanciare un prodotto nuovo.
> Prima di proporre qualsiasi cosa vogliamo capire come lavorate oggi: come scegliete prezzo e formato, cosa è andato bene e cosa no nell'ultimo lancio.
> Avreste 20–30 minuti per una chiamata nelle prossime settimane? Non vendiamo nulla in questa chiamata; prendiamo appunti solo in forma anonima.
> Se preferite non essere ricontattati, basta rispondere "no grazie" e non scriveremo più.
>
> [nome] · [ruolo] · [contatto del progetto]

### 4.2 Proposta di studio gratis in cambio delle vendite reali

Solo a chi ha già parlato con noi o ha chiesto informazioni.

> **Oggetto:** Uno studio gratis sul vostro prossimo prodotto
>
> Buongiorno [nome],
> grazie per la chiacchierata del [data]. Come anticipato, cerchiamo 10 brand con cui provare Campione su un prodotto vero, prima del lancio.
>
> **Cosa ricevete, gratis:**
> - un **report PDF** sul prodotto: fascia di prezzo, quanti clienti lo comprerebbero e perché, margini, verdetto "lancia, modifica o fermati" e scenari a confronto. Ogni percentuale ha il suo intervallo e un indice di affidabilità;
> - una **call di 30–45 minuti** per leggere insieme il report;
> - i **file CSV** con i dati dello studio.
>
> **Cosa vi chiediamo:**
> - la scheda del prodotto (descrizione, confezione, prezzo indicativo, costi di massima);
> - dopo il lancio, le **vendite reali** del prodotto: [unità vendute a settimana per le prime N settimane, da decidere], solo in forma aggregata. Ci servono per misurare quanto le stime si avvicinano alla realtà e per migliorarle.
>
> **Cosa è bene sapere:**
> - i clienti dello studio sono **simulati**: profili costruiti con dati Istat a cui un modello di intelligenza artificiale fa scrivere un commento. Tendono a essere più ottimisti delle persone vere e a esagerare le differenze tra gruppi; il report lo dice e lo tiene in conto;
> - è una **stima del rischio, non una previsione delle vendite**: non garantiamo risultati;
> - i vostri dati restano riservati e li usiamo solo per lo studio e, in forma anonima, per migliorare il metodo. [Accordo di riservatezza e uso dei dati: testo da preparare, da verificare con un consulente.]
>
> Consegna in [5–10 giorni lavorativi, ipotesi da confermare]. Se vi interessa, fissiamo una call per scegliere il prodotto.

### 4.3 Proposta a pagamento

Da scrivere quando il listino è deciso (§1). Stessa struttura della 4.2, con prezzo e livello (simulato o con 20 interviste vere) e senza la richiesta delle vendite come condizione.

## 5. Presentazione per le agenzie (5 agenzie)

Testo per 6 slide, da usare in una call di 20 minuti **dopo** che l'agenzia ha accettato di parlarci (le 3 conversazioni sul problema vengono prima, con la traccia per agenzie).

1. **Il problema dei vostri clienti.** I brand lanciano prodotti senza sapere se e a che prezzo venderanno. Le ricerche tradizionali costano e richiedono settimane.
2. **Cosa fa Campione.** Un panel di clienti simulati italiani, costruiti sui dati Istat per età, sesso, area e reddito, che leggono la scheda di un prodotto e rispondono: lo comprerei? a che prezzo? perché?
3. **Cosa esce.** Fascia di prezzo, percentuali di sì, forse e no per segmento con intervallo e affidabilità, commenti, margini e scenari. Report PDF, call e CSV.
4. **I limiti, detti chiaramente.** I clienti simulati sono più ottimisti e esagerano le differenze tra segmenti. Per questo esiste il livello con 20 interviste vere, e il metodo è in validazione: non dichiariamo un'accuratezza finché non è misurata.
5. **Come potremmo lavorare insieme.** Studi per i vostri clienti a [listino §1], oppure accesso diretto al panel (da valutare: criterio DEC-01, almeno 2 agenzie paganti e oltre il 50% dei ricavi).
6. **Prossimo passo.** Uno studio pilota su un prodotto di un vostro cliente, alle condizioni del §4.2.

## 6. Avanzamento (solo numeri aggregati)

Aggiornare a ogni settimana. Una riga per settimana; i dettagli per brand stanno nella lista privata.

| Settimana | Brand in lista (beauty / food) | Contattati | Risposte | Conversazioni fatte (brand / agenzie) | Studi gratis accettati | Studi pagati (simulati / con interviste) | Vendite reali ricevute | Agenzie paganti | Ricavi da agenzie / ricavi da studi |
|---|---|---|---|---|---|---|---|---|---|
| 16/12/2026 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | — |

**Obiettivi** (piano a 10 settimane, ADR 0007, criteri DEC-01 in review-direzione §6.1):
- 50 brand in lista; 10 studi gratis accettati; 5 agenzie a cui presentare il panel;
- 8 conversazioni sul problema: 5 brand e 3 agenzie, appunti anonimi in `conversazioni/`;
- almeno 3 brand o agenzie disponibili per la demo di DEMO-02 (#37);
- settimana 10: **≥ 5 aziende distinte** con almeno un incasso ricevuto e non rimborsato per uno studio B, **≥ 290 €** per studio, contando a parte studi simulati e studi con interviste;
- canale agenzie: **≥ 2 agenzie paganti** e **ricavi da agenzie > 50%** dei ricavi da studi pagati nelle settimane 6–10.

Fatture e incassi restano fuori dal repo: qui solo i conteggi.

## 7. Cosa resta da fare (fuori dal repo)

- [ ] Lorenzo decide il listino (§1) e le regole di contatto (§3), dopo il parere di un consulente sul punto 1.
- [ ] Testo dell'accordo per lo studio gratis: riservatezza, dati di vendita richiesti, uso anonimo per migliorare il metodo.
- [ ] Lista privata dei 50 brand con i criteri del §2.
- [ ] Pagina pubblica "candidati per uno studio gratis", con consenso (§3, punto 3).
- [ ] 8 conversazioni, con appunti anonimi in `conversazioni/` e stato aggiornato in `conversazioni/README.md`.
- [ ] Aggiornamento settimanale della tabella del §6.
