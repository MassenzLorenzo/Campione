# Licenze dei dataset, privacy e AI Act (DAT-02, DAT-03)

Controllo fatto il 16 dicembre 2026, prima della beta pubblica. **Non è un parere legale**: prima di aprire la beta, licenze, informativa e obblighi dell'AI Act vanno rivisti da un consulente privacy.

Legenda: **verificato** = letto sulla fonte indicata; **da verificare** = la fonte non lo dice o non è stato possibile leggerla; **da decidere** = dipende da una scelta non ancora presa.

Le fonti di DAT-03 sono state lette tramite ricerca web: la rete dell'ambiente di sviluppo non apre direttamente EUR-Lex, Prolific e le pagine dei fornitori. Per questo i punti che dipendono dal testo esatto sono marcati **da verificare**.

## 1. Dataset: licenza e uso consentito

| Dataset | Dove lo usiamo | Licenza | Uso commerciale | Obblighi | Stato |
|---|---|---|---|---|---|
| **Istat** (popolazione, famiglie, reddito) | Profili dei clienti simulati (DAT-01, `apps/api/data/istat/`) | Creative Commons Attribuzione 4.0 (CC BY 4.0) | Sì | Citare la fonte ("Fonte: elaborazione Campione su dati Istat"), mettere il link alla licenza, dire che i dati sono stati elaborati | Verificato ([note legali Istat](https://www.istat.it/note-legali/), [open data Istat](https://www.istat.it/dati/open-data/)). La pagina inglese degli open data cita ancora la versione 3.0: vale la 4.0 delle note legali |
| **Amazon Reviews 2023** (McAuley Lab, UCSD) | Previsto per il motore, non ancora usato | Nessuna licenza dichiarata | Non stabilito | Le recensioni sono testi di utenti Amazon: anche senza licenza del laboratorio restano i diritti degli autori e le condizioni d'uso di Amazon | **Escluso** (vedi §1.1). Il dataset su Hugging Face non indica una licenza e, in una discussione pubblica, i curatori rispondono di non assegnarne una ([discussione](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023/discussions/1), [scheda del dataset](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)) |
| **Open Food Facts** | Previsto per i prodotti food, non ancora usato | Database: Open Database License (ODbL). Singoli contenuti: Database Contents License (DbCL). Foto: Creative Commons Attribuzione Condividi allo stesso modo (CC BY-SA) | Sì | Citare Open Food Facts in ogni uso pubblico. Se pubblichiamo un database derivato, va rilasciato anch'esso con ODbL (condivisione dei dati derivati). Le foto possono contenere marchi o grafiche di terzi | Verificato sulla [guida alle licenze di Open Food Facts](https://openfoodfacts.github.io/openfoodfacts-server/api/tutorials/license-be-on-the-legal-side) e sulla [pagina ODbL del wiki](https://wiki.openfoodfacts.org/ODBL_License). **Da verificare** la versione di CC BY-SA delle foto: le pagine di Open Food Facts trovate non la indicano |
| **M5** (vendite Walmart, competizione Kaggle) | Previsto per allenare le previsioni (modalità "con storico"), non ancora usato | Regole della competizione Kaggle | **No**: solo uso non commerciale, cioè competizione, forum Kaggle, ricerca accademica e didattica | Non dare accesso ai dati a chi non ha accettato le regole | **Escluso** (vedi §1.1). Le regole di Kaggle ([regole M5](https://www.kaggle.com/c/m5-forecasting-accuracy/rules)) le ho lette solo tramite il motore di ricerca. Una copia su Zenodo dichiara CC BY 4.0 ([Zenodo](https://zenodo.org/records/12636070)). Il repo [M5-methods](https://github.com/Mcompetitions/M5-methods) non indica una licenza dei dati |
| **Segnali di mercato raccolti a mano** (VAL-01, `data/validazione/`) | Validazione dei clienti simulati | Dati pubblici letti da Amazon.it e dai siti dei brand | Non stabilito | Le condizioni d'uso di Amazon vietano gli strumenti automatici di estrazione dati. La raccolta di VAL-01 è stata fatta a mano | **Da verificare** sulle "Condizioni generali di uso e vendita" attuali di Amazon.it (link in fondo al sito): non sono riuscito a leggerne il testo. Il divieto di estrazione automatica viene dalle Conditions of Use in inglese, lette tramite ricerca |

Per il modello di embedding (`paraphrase-multilingual-MiniLM-L12-v2`, licenza Apache 2.0) vale quanto scritto in `docs/decisions/0003-metodo-ssr.md`.

### 1.1 Decisione su M5 e Amazon Reviews 2023

**Proposta (da confermare nella review): escluderli entrambi dal prodotto.** Si possono usare solo per prove interne che non finiscono nel prodotto né nei report ai clienti.

- **M5.** Le due fonti si contraddicono: Kaggle limita i dati all'uso non commerciale, la copia su Zenodo dichiara CC BY 4.0. Non è verificato che chi ha caricato la copia su Zenodo avesse il diritto di cambiare licenza ai dati di Walmart (**da verificare**). Finché non è chiarito, vale la regola più restrittiva, cioè Kaggle. Per chiarire servirebbe un permesso scritto degli organizzatori: non vale la pena per il prototipo, perché la modalità "con storico" usa i dati di vendita del cliente.
- **Amazon Reviews 2023.** Senza licenza non c'è un permesso d'uso. Per i commenti dei clienti simulati bastano i dati Istat e i modelli. Se in futuro servissero recensioni vere, si cerca un dataset con licenza esplicita.

### 1.2 Cosa vuol dire per la beta

- **Istat**: si può usare. Serve la citazione visibile nell'interfaccia o nel report.
- **Open Food Facts**: si può usare con la citazione. Se mai pubblicassimo un database derivato, quel database andrebbe condiviso con licenza ODbL.
- **M5** e **Amazon Reviews 2023**: esclusi (§1.1). Coerente con `docs/architettura.md`, che li lascia fuori dal prototipo.

## 2. Servizi usati e regione dei dati

| Servizio | A cosa serve | Regione dei dati | Accordo sul trattamento dei dati (DPA) | Stato |
|---|---|---|---|---|
| **Vercel** | Hosting del web (`apps/web`) | Francoforte (`fra1`). La regione predefinita sarebbe Washington (`iad1`) | Il DPA di Vercel riguarda i piani Pro ed Enterprise. Per il piano gratuito (Hobby) non è chiaro | `fra1` impostato in INF-04 (#57, `docs/deploy.md`). Fonti: [regioni delle funzioni](https://vercel.com/docs/functions/configuring-functions/region), [DPA](https://vercel.com/legal/dpa). **Da decidere** il piano in base al DPA |
| **Hosting dell'API** | API (`apps/api`) e worker delle simulazioni | **Da decidere** | **Da decidere** | La prova gratuita di Railway è scaduta: la scelta è di nuovo aperta. Se resta Railway: regione EU West, Amsterdam (`europe-west4-drams3a`), e DPA con le clausole contrattuali standard UE (decisione 2021/914), verificati tramite ricerca ([regioni](https://docs.railway.com/deployments/regions), [DPA](https://railway.com/legal/dpa)) |
| **Neon** | Database Postgres | AWS Francoforte (`aws-eu-central-1`) | **Da verificare** | Scelto nell'ADR `docs/decisions/0005-database-postgres-ue.md` |
| **Provider dei modelli (LLM)** | Commenti dei clienti simulati | **Da decidere** | **Da decidere** | Scelta in MOT-01 (#7). Requisiti nel §4 |
| **Embedding** | Da commento a voto 1–5 (metodo SSR) | Sul nostro server, quindi la regione dell'hosting dell'API | Non serve: nessun servizio esterno | Deciso nell'ADR 0003 |
| **Accesso con email** | Login degli utenti | **Da decidere** | **Da decidere** | Scelta in APP-01 (#11). L'ADR 0005 cita Supabase Auth come possibilità |
| **Prolific** | Reclutare persone vere per le interviste (VAL-04, #60) | **Da verificare** | **Da verificare** (§5) | Da usare solo dopo VAL-04 |

Anche quando funzioni e database sono in UE, log, analisi e assistenza dei fornitori statunitensi possono passare dagli Stati Uniti: **da verificare** nell'elenco dei sub-responsabili di ciascun fornitore prima della beta.

## 3. AI Act

### 3.1 Campione non è un sistema ad alto rischio

L'Allegato III elenca otto aree ad alto rischio: biometria, infrastrutture critiche, istruzione e formazione, lavoro e gestione dei lavoratori, accesso a servizi essenziali (per esempio merito creditizio e prezzi di assicurazioni vita e salute delle persone), attività di contrasto, migrazione e controllo delle frontiere, giustizia e processi democratici. Conta l'uso previsto, non la tecnologia.

Campione stima come reagirebbero dei clienti a un **prodotto**: non valuta persone, non decide su lavoro, credito o servizi, non fa profilazione di persone reali. **Non rientra nell'Allegato III** (valutazione nostra, da far confermare). Fonti: [Allegato III, AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3), [Bundesnetzagentur, sistemi ad alto rischio](https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/09_HighRisk/start.html).

Da ricontrollare se un giorno Campione valutasse persone (per esempio candidati o clienti finali singoli).

### 3.2 Articolo 50: trasparenza sui testi generati

| Obbligo | Cosa dice | Vale per Campione? | Stato |
|---|---|---|---|
| **Art. 50(1)**: avvisare chi parla con un'AI | Chi fornisce un sistema che interagisce direttamente con persone deve dire loro che stanno parlando con un'AI | Oggi no: gli utenti non chattano con i clienti simulati e lo step 6 importa risposte da CSV. **Sì** se in futuro un'AI intervistasse persone vere | Da ricontrollare quando cambia lo step 6 |
| **Art. 50(2)**: marcare i contenuti generati | Chi fornisce un sistema AI che genera testo sintetico deve marcarlo in un formato leggibile dalle macchine e rilevabile come generato dall'AI | **Sì, probabilmente.** I commenti dei clienti simulati sono testo generato, e Campione è il fornitore del sistema che li genera, anche se usa il modello di un altro. Il fornitore del sistema può appoggiarsi alla marcatura del modello o a una soluzione esterna, purché il risultato rispetti la norma | **Da verificare** sul testo delle linee guida: come marcare il testo in pratica |
| Esenzione "tra aziende" | Le linee guida prevedono un'esenzione stretta per contenuti usati solo in contesti chiusi tra aziende o industriali | **Da non usare**: i report sono fatti per circolare (soci, agenzie, investitori), e l'esenzione non vale se i contenuti possono essere condivisi fuori | Valutazione nostra |
| **Art. 50(4)**: testi su temi di interesse pubblico | Chi usa un sistema per pubblicare testi generati che informano il pubblico su temi di interesse pubblico deve dichiararlo | No: i commenti riguardano prodotti e vanno al cliente, non al pubblico | Valutazione nostra |

**Date.** L'articolo 50 si applica dal **2 agosto 2026**. Il rinvio al **2 dicembre 2026** per la marcatura vale solo per i sistemi già sul mercato prima del 2 agosto 2026. Campione non lo era, quindi **deve rispettare la marcatura dal lancio della beta**.

**Fonti** (lette tramite ricerca):
- [articolo 50, AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50);
- [FAQ della Commissione sull'articolo 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act);
- [linee guida della Commissione sull'articolo 50, C/2026/6005](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AC_202606005);
- [Codice di buone pratiche sulla marcatura dei contenuti generati](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content), volontario, pubblicato il 10 giugno 2026;
- [Bird & Bird, ruoli lungo la catena](https://www.twobirds.com/en/insights/2026/european-commission-adopts-final-guidelines-on-ai-act-article-50-transparency-obligations-first-impr) e [Faegre Drinker, esenzione tra aziende](https://www.faegredrinker.com/en/insights/publications/2026/7/eu-ai-act-commission-confirms-transparency-code-of-practice-as-adequate-and-publishes-final-version-of-its-guidelines-on-transparency-obligations), studi legali, non fonti ufficiali.

**Da verificare** sul testo ufficiale del regolamento modificato dal Digital Omnibus: numero e data del regolamento di modifica (le fonti secondarie citano il Regolamento (UE) 2026/1744), e durata esatta del rinvio.

### 3.3 Avviso sui contenuti generati dall'AI

Testo proposto per l'app (step 4, 3 e 7) e per il report (REP-01, #43). Va mostrato **accanto ai commenti e ai numeri**, non solo in una pagina di note.

**Versione breve** (sotto i commenti dei clienti simulati):

> Commenti scritti dall'intelligenza artificiale per clienti simulati, non da persone vere.

**Versione completa** (report, sezione "Metodo e limiti", e pagina di aiuto dell'app):

> **Come sono fatti questi risultati**
> I clienti di questo studio sono simulati: profili costruiti con i dati Istat sulla popolazione italiana, a cui un modello di intelligenza artificiale fa scrivere un commento sul prodotto. Nessuna persona vera ha letto o commentato il prodotto, salvo dove il report dice "persone vere".
> I clienti simulati tendono a essere più ottimisti delle persone vere e a esagerare le differenze tra gruppi, per esempio tra fasce d'età. Per questo ogni percentuale ha un intervallo e un indice di affidabilità.
> È una stima del rischio, non una previsione delle vendite.
> Modello: [nome e versione] · Data: [data della simulazione] · Codice della simulazione: [seed]

**Marcatura leggibile dalle macchine** (art. 50(2)): oltre all'avviso visibile, testi esportati e PDF devono portare un'indicazione nei metadati. Per esempio, nel PDF il campo "Producer" o "Keywords" con "contenuto generato dall'AI", e nell'API un campo `generato_da_ai: true` sui commenti. **Da verificare** che basti rispetto al Codice di buone pratiche, che prevede metadati firmati digitalmente e con marca temporale.

## 4. Fornitore dei modelli: cosa chiedere (MOT-01, #7)

Il fornitore riceve i testi dei prodotti e dei prompt, cioè dati aziendali dei clienti, a volte riservati. Il provider non è ancora scelto: **da decidere** in MOT-01. Requisiti minimi:

| Requisito | Perché | Stato |
|---|---|---|
| DPA firmato (art. 28 GDPR), con elenco dei sub-responsabili | I prompt possono contenere dati personali dell'utente o dati riservati | Da decidere |
| Trattamento in UE, oppure trasferimento con clausole contrattuali standard | Vincolo "dati in UE" del progetto | Da decidere |
| Nessun uso dei dati per allenare i modelli | Riservatezza dei prodotti dei clienti | Da decidere |
| Conservazione dei prompt breve o nulla | Minimizzazione | Da decidere |

Cosa riporta la review della direzione (STR-01, #41), con fonti consultate il 16/12/2026 e **da riconfermare** al momento della scelta:
- l'API diretta di Anthropic non offre residenza dei dati in UE; la via UE passa da Bedrock o Vertex;
- OpenAI offre la residenza in UE per clienti idonei, previa approvazione e con un sovrapprezzo;
- entrambi conservano i dati fino a 30 giorni, salvo accordi di conservazione zero.

## 5. Prolific (VAL-04, #60)

| Punto | Cosa risulta | Stato |
|---|---|---|
| **DPA** | Secondo la guida di Prolific, la maggior parte degli studi gira su piattaforme esterne di questionari: le risposte stanno lì e Prolific in genere non le vede né le conserva. Per i sondaggi brevi dentro la piattaforma, invece, Prolific tratta le risposte per conto del ricercatore. Il ricercatore può essere titolare del trattamento. La University of Washington riporta che Prolific non ha firmato il suo accordo sui dati | Letti da Lorenzo nella review: [guida di Prolific su protezione dei dati](https://researcher-help.prolific.com/en/articles/445118-data-protection-and-privacy) e [University of Washington](https://www.engr.washington.edu/mycoe/research/resources/recruitment-marketplaces/prolific). La [pagina legale](https://www.prolific.com/privacy-and-legal) rimanda solo all'Handbook su Notion. **Da verificare** se Prolific firma un DPA con un'azienda: da chiedere a Prolific o da cercare nell'Handbook ("More Data Protection Information") |
| **Chi è titolare delle risposte** | Il ricercatore, cioè Campione o il cliente che commissiona lo studio: **da decidere** chi dei due | Da decidere |
| **Dati ricevuti** | Risposte collegate a un codice Prolific, senza nomi o email. Sono dati **pseudonimi**, quindi ancora dati personali per il GDPR | **Da verificare** nella guida di Prolific o nell'Handbook |
| **Consenso e informativa ai partecipanti** | Tocca al ricercatore: informativa prima della raccolta, base giuridica, eventuali trasferimenti fuori UE | Da fare (§6.2) |
| **Regione dei dati** | Dove Prolific conserva i dati | **Da verificare** |

Aggiornamento VAL-04: secondo le pagine di Prolific riassunte dalla ricerca web, Prolific si dichiara titolare dei dati degli account e non responsabile per conto dei ricercatori, quindi senza DPA, tranne per lo strumento in beta per sondaggi brevi. **Da verificare**: dettagli e domande per Prolific in `docs/strategia/prolific.md` §4.

Conseguenze per Campione:
- nel CSV dello step 6 **non va salvato il codice Prolific**: si sostituisce con un numero progressivo prima dell'import, così le risposte nel nostro database diventano anonime (CLAUDE.md: niente dati personali reali);
- i questionari girano su un nostro strumento o su uno strumento esterno con DPA: va scelto in VAL-04.

## 6. Quali dati personali tratta Campione

| Dato | Di chi | Dove arriva | Note |
|---|---|---|---|
| Email e dati di accesso | Utenti (brand, negozi, agenzie) | Servizio di accesso (da decidere) e database | Necessari per usare l'app |
| Scheda prodotto, prezzi e costi | Utenti | Database, provider dei modelli | Di solito dati aziendali, non personali, ma possono essere riservati |
| Risposte delle persone vere (step 6, import CSV) | Persone intervistate, anche tramite Prolific | Database | Devono essere **anonime**: niente nomi, email, telefoni o codici Prolific nel CSV (regola di `CLAUDE.md`). L'interfaccia di import deve dirlo |
| Vendite reali (step 8) | Utenti | Database | Dati aziendali |
| Clienti simulati | Nessuno | Database | Profili statistici generati da dati Istat aggregati: non sono persone reali |

### 6.1 Bozza di informativa privacy per gli utenti della beta

> **Bozza da completare e far rivedere a un legale.** I punti tra parentesi quadre sono da compilare. La struttura segue i contenuti obbligatori dell'articolo 13 del GDPR ([Regolamento UE 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [guida del Garante sull'informativa](https://www.garanteprivacy.it/temi/informativa)).

**Informativa sul trattamento dei dati personali · Campione (beta)**

1. **Titolare del trattamento.** [Nome, sede e email di contatto del titolare]. Responsabile della protezione dei dati (DPO): [se nominato, contatto; altrimenti togliere la voce].
2. **Quali dati raccogliamo.** L'email con cui accedi, i dati che inserisci sui tuoi prodotti (descrizione, prezzi, costi, vendite) e i file che carichi con le risposte delle persone che hai intervistato. Chiediamo che questi file non contengano nomi, email o altri dati che permettano di riconoscere le persone.
3. **Perché li usiamo e su quale base.**
   - Farti accedere e far funzionare le simulazioni: esecuzione del contratto (art. 6.1.b).
   - Migliorare l'affidabilità delle stime confrontandole con i risultati reali, in forma aggregata: [legittimo interesse (art. 6.1.f) o consenso (art. 6.1.a), da decidere].
   - Mandarti comunicazioni sulla beta: [consenso, se previsto].
4. **A chi li comunichiamo.** Ai fornitori che ci aiutano a far funzionare il servizio, nominati responsabili del trattamento: hosting del sito (Vercel), [hosting dell'API], database (Neon), [provider dei modelli], [servizio di accesso]. Non vendiamo i tuoi dati e non li facciamo usare per allenare modelli di intelligenza artificiale.
5. **Dove li trattiamo.** Su server nell'Unione europea: [Francoforte, più la regione dell'hosting dell'API]. Se un fornitore tratta dati fuori dall'UE, il trasferimento avviene con le clausole contrattuali standard della Commissione europea o con un'altra garanzia prevista dal GDPR: [elenco da completare].
6. **Per quanto tempo.** [Per tutta la durata della beta e per N mesi dopo, poi li cancelliamo]. Puoi chiederci di cancellare i tuoi dati in qualsiasi momento.
7. **I tuoi diritti.** Puoi chiedere di accedere ai tuoi dati, correggerli, cancellarli, limitarne l'uso, riceverli in un formato leggibile (portabilità) e opporti al trattamento. Se il trattamento si basa sul consenso, puoi ritirarlo quando vuoi. Scrivi a [email].
8. **Reclamo.** Puoi fare reclamo al Garante per la protezione dei dati personali ([garanteprivacy.it](https://www.garanteprivacy.it)).
9. **Obbligo di fornire i dati.** L'email serve per accedere: senza, non puoi usare la beta. Gli altri dati li inserisci tu, quando servono a un test.
10. **Intelligenza artificiale e decisioni automatizzate.** Campione produce stime con clienti simulati dall'intelligenza artificiale; i loro commenti sono generati dall'AI e sono indicati come tali. Le stime riguardano prodotti, non persone, e non prendono decisioni che ti riguardano.

### 6.2 Bozza di informativa per i partecipanti alle interviste (Prolific)

> **Bozza da far rivedere a un legale**, da mostrare all'inizio del questionario, prima di qualsiasi domanda.

**Informativa per chi partecipa al questionario**

1. **Chi siamo.** [Titolare: Campione o il brand che commissiona lo studio, da decidere], [contatto].
2. **Cosa raccogliamo.** Le tue risposte al questionario su un prodotto. Non chiediamo nome, email o altri dati che ti identificano. Riceviamo da Prolific solo il tuo codice partecipante, che usiamo per il pagamento e poi sostituiamo con un numero.
3. **Perché.** Per capire come le persone giudicano un prodotto nuovo e confrontare le risposte con quelle di clienti simulati dall'intelligenza artificiale. Base giuridica: [consenso (art. 6.1.a), da confermare].
4. **Con chi le condividiamo.** Con il brand che ha commissionato lo studio, solo in forma aggregata o anonima.
5. **Per quanto tempo.** [N mesi], poi le cancelliamo o le rendiamo anonime.
6. **I tuoi diritti.** Accesso, rettifica, cancellazione, limitazione, opposizione, portabilità; puoi ritirare il consenso in qualsiasi momento, fino a quando le risposte non sono rese anonime. Reclamo al Garante ([garanteprivacy.it](https://www.garanteprivacy.it)).
7. **Consenso.** [Casella: "Ho letto l'informativa e accetto di partecipare"].

## 7. Da fare prima della beta

- [ ] Confermare l'esclusione di M5 e Amazon Reviews 2023 (§1.1).
- [ ] Rileggere sulle pagine originali le fonti marcate "da verificare" (regole Kaggle M5, condizioni d'uso Amazon.it, versione CC BY-SA delle foto Open Food Facts, linee guida sull'articolo 50, regolamento di modifica dell'AI Act).
- [ ] Scegliere l'hosting dell'API in UE, con DPA.
- [ ] Decidere il piano Vercel in base al DPA.
- [ ] MOT-01: scegliere il provider dei modelli con i requisiti del §4 e completare la riga nella tabella del §2.
- [ ] APP-01: scegliere il servizio di accesso e la regione.
- [ ] Art. 50(2): decidere come marcare i commenti generati (metadati del PDF e campo nell'API) e farlo confermare.
- [ ] Mostrare l'avviso del §3.3 nell'app (S4-02, S3-02, S7-03) e nel report (REP-01).
- [ ] Completare le informative del §6 (titolare, conservazione, basi giuridiche) e farle rivedere.
- [ ] VAL-04: decidere chi è titolare delle risposte Prolific e dove gira il questionario.
- [ ] Mostrare la citazione Istat nell'interfaccia o nel report (REP-01).
- [ ] Dire nell'import CSV dello step 6 che il file non deve contenere dati personali né codici Prolific (S6-01).
