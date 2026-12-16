# Licenze dei dataset e privacy (DAT-02)

Controllo fatto il 16 dicembre 2026, prima della beta pubblica. **Non è un parere legale**: prima di aprire la beta, licenze e informativa vanno riviste da un consulente privacy.

Legenda: **verificato** = letto sulla fonte indicata; **da verificare** = la fonte non lo dice o non è stato possibile leggerla; **da decidere** = dipende da una scelta non ancora presa.

## 1. Dataset: licenza e uso consentito

| Dataset | Dove lo usiamo | Licenza | Uso commerciale | Obblighi | Stato |
|---|---|---|---|---|---|
| **Istat** (popolazione, famiglie, reddito) | Profili dei clienti simulati (DAT-01, `apps/api/data/istat/`) | Creative Commons Attribuzione 4.0 (CC BY 4.0) | Sì | Citare la fonte ("Fonte: elaborazione Campione su dati Istat"), mettere il link alla licenza, dire che i dati sono stati elaborati | Verificato ([note legali Istat](https://www.istat.it/note-legali/), [open data Istat](https://www.istat.it/dati/open-data/)). La pagina inglese degli open data cita ancora la versione 3.0: vale la 4.0 delle note legali |
| **Amazon Reviews 2023** (McAuley Lab, UCSD) | Previsto per il motore, non ancora usato | Nessuna licenza dichiarata | Non stabilito | Le recensioni sono testi di utenti Amazon: anche senza licenza del laboratorio restano i diritti degli autori e le condizioni d'uso di Amazon | **Da verificare**. Il dataset su Hugging Face non indica una licenza e, in una discussione pubblica, i curatori rispondono di non assegnarne una ([discussione](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023/discussions/1), [scheda del dataset](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)) |
| **Open Food Facts** | Previsto per i prodotti food, non ancora usato | Database: Open Database License (ODbL). Singoli contenuti: Database Contents License (DbCL). Foto: Creative Commons Attribuzione Condividi allo stesso modo (CC BY-SA) | Sì | Citare Open Food Facts in ogni uso pubblico. Se pubblichiamo un database derivato, va rilasciato anch'esso con ODbL (condivisione dei dati derivati). Le foto possono contenere marchi o grafiche di terzi | Verificato sulla [guida alle licenze di Open Food Facts](https://openfoodfacts.github.io/openfoodfacts-server/api/tutorials/license-be-on-the-legal-side) e sulla [pagina ODbL del wiki](https://wiki.openfoodfacts.org/ODBL_License). **Da verificare** la versione di CC BY-SA delle foto: le pagine di Open Food Facts trovate non la indicano |
| **M5** (vendite Walmart, competizione Kaggle) | Previsto per allenare le previsioni (modalità "con storico"), non ancora usato | Regole della competizione Kaggle | **No**: solo uso non commerciale, cioè competizione, forum Kaggle, ricerca accademica e didattica | Non dare accesso ai dati a chi non ha accettato le regole | Le regole di Kaggle ([regole M5](https://www.kaggle.com/c/m5-forecasting-accuracy/rules)) le ho lette solo tramite il motore di ricerca, non dalla pagina: **da verificare** sul testo attuale. Una copia su Zenodo dichiara CC BY 4.0 ([Zenodo](https://zenodo.org/records/12636070)), ma non cambia le condizioni dei dati scaricati da Kaggle. Il repo [M5-methods](https://github.com/Mcompetitions/M5-methods) non indica una licenza dei dati |
| **Segnali di mercato raccolti a mano** (VAL-01, `data/validazione/`) | Validazione dei clienti simulati | Dati pubblici letti da Amazon.it e dai siti dei brand | Non stabilito | Le condizioni d'uso di Amazon vietano gli strumenti automatici di estrazione dati. La raccolta di VAL-01 è stata fatta a mano | **Da verificare** sulle "Condizioni generali di uso e vendita" attuali di Amazon.it (link in fondo al sito): non sono riuscito a leggerne il testo. Il divieto di estrazione automatica viene dalle Conditions of Use in inglese, lette tramite ricerca |

Per il modello di embedding (`paraphrase-multilingual-MiniLM-L12-v2`, licenza Apache 2.0) vale quanto scritto in `docs/decisions/0003-metodo-ssr.md`.

**Cosa vuol dire per la beta**
- **Istat**: si può usare. Serve la citazione visibile nell'interfaccia o nel report.
- **Amazon Reviews 2023** e **M5**: da non usare in un prodotto commerciale finché la licenza non è chiarita. Per M5 l'uso commerciale è escluso dalle regole Kaggle lette tramite la ricerca. Coerente con `docs/architettura.md`, che li lascia fuori dal prototipo.
- **Open Food Facts**: si può usare con la citazione. Se mai pubblicassimo un database derivato, quel database andrebbe condiviso con licenza ODbL.

## 2. Servizi usati e regione dei dati

| Servizio | A cosa serve | Regione dei dati | Accordo sul trattamento dei dati (DPA) | Stato |
|---|---|---|---|---|
| **Vercel** | Hosting del web (`apps/web`) | La regione predefinita delle funzioni è Washington (`iad1`). Va impostata Francoforte (`fra1`) | Il DPA di Vercel riguarda i piani Pro ed Enterprise. Per il piano gratuito (Hobby) non è chiaro | Regioni verificate ([regioni delle funzioni](https://vercel.com/docs/functions/configuring-functions/region)), DPA ([testo](https://vercel.com/legal/dpa)). **Da decidere** in INF-04: impostare `fra1` e scegliere il piano |
| **Railway** | Hosting dell'API (`apps/api`) e worker delle simulazioni | EU West, Amsterdam (`europe-west4-drams3a`), disponibile anche sui piani Trial e Hobby | Sì, con le clausole contrattuali standard UE (decisione 2021/914) | Verificato tramite ricerca ([regioni](https://docs.railway.com/deployments/regions), [Railway Metal](https://docs.railway.com/railway-metal), [DPA](https://railway.com/legal/dpa)). **Da verificare** nel pannello di Railway, perché una discussione della community segnala nomi delle regioni diversi tra pannello e documentazione |
| **Neon** | Database Postgres | AWS Francoforte (`aws-eu-central-1`) | **Da verificare** | Scelto nell'ADR `docs/decisions/0005-database-postgres-ue.md` |
| **Provider dei modelli (LLM)** | Commenti dei clienti simulati | **Da decidere** | **Da decidere** | Scelta in MOT-01 (#7). Contano tre cose: dove vengono trattati i testi inviati, se il provider li conserva o li usa per allenare i modelli, se c'è un DPA |
| **Embedding** | Da commento a voto 1–5 (metodo SSR) | Sul nostro server, quindi la regione di Railway | Non serve: nessun servizio esterno | Deciso nell'ADR 0003 |
| **Accesso con email** | Login degli utenti | **Da decidere** | **Da decidere** | Scelta in APP-01 (#11). L'ADR 0005 cita Supabase Auth come possibilità |

Anche quando funzioni e database sono in UE, log, analisi e assistenza dei fornitori statunitensi possono passare dagli Stati Uniti: **da verificare** nell'elenco dei sub-responsabili di ciascun fornitore prima della beta.

## 3. Quali dati personali tratta Campione

| Dato | Di chi | Dove arriva | Note |
|---|---|---|---|
| Email e dati di accesso | Utenti (brand, negozi, agenzie) | Servizio di accesso (da decidere) e database | Necessari per usare l'app |
| Scheda prodotto, prezzi e costi | Utenti | Database, provider dei modelli | Di solito dati aziendali, non personali, ma possono essere riservati |
| Risposte delle persone vere (step 6, import CSV) | Persone intervistate dall'utente | Database | Devono essere **anonime**: niente nomi, email o telefoni nel CSV (regola di `CLAUDE.md`). L'interfaccia di import deve dirlo |
| Vendite reali (step 8) | Utenti | Database | Dati aziendali |
| Clienti simulati | Nessuno | Database | Profili statistici generati da dati Istat aggregati: non sono persone reali |

## 4. Bozza di informativa privacy per la beta

> **Bozza da completare e far rivedere a un legale.** I punti tra parentesi quadre sono da compilare. La struttura segue i contenuti obbligatori dell'articolo 13 del GDPR ([Regolamento UE 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [guida del Garante sull'informativa](https://www.garanteprivacy.it/temi/informativa)).

**Informativa sul trattamento dei dati personali · Campione (beta)**

1. **Titolare del trattamento.** [Nome, sede e email di contatto del titolare]. Responsabile della protezione dei dati (DPO): [se nominato, contatto; altrimenti togliere la voce].
2. **Quali dati raccogliamo.** L'email con cui accedi, i dati che inserisci sui tuoi prodotti (descrizione, prezzi, costi, vendite) e i file che carichi con le risposte delle persone che hai intervistato. Chiediamo che questi file non contengano nomi, email o altri dati che permettano di riconoscere le persone.
3. **Perché li usiamo e su quale base.**
   - Farti accedere e far funzionare le simulazioni: esecuzione del contratto (art. 6.1.b).
   - Migliorare l'affidabilità delle stime confrontandole con i risultati reali, in forma aggregata: [legittimo interesse (art. 6.1.f) o consenso (art. 6.1.a), da decidere].
   - Mandarti comunicazioni sulla beta: [consenso, se previsto].
4. **A chi li comunichiamo.** Ai fornitori che ci aiutano a far funzionare il servizio, nominati responsabili del trattamento: hosting del sito (Vercel), hosting dell'API (Railway), database (Neon), [provider dei modelli], [servizio di accesso]. Non vendiamo i tuoi dati.
5. **Dove li trattiamo.** Su server nell'Unione europea: [Francoforte e Amsterdam, da confermare]. Se un fornitore tratta dati fuori dall'UE, il trasferimento avviene con le clausole contrattuali standard della Commissione europea o con un'altra garanzia prevista dal GDPR: [elenco da completare].
6. **Per quanto tempo.** [Per tutta la durata della beta e per N mesi dopo, poi li cancelliamo]. Puoi chiederci di cancellare i tuoi dati in qualsiasi momento.
7. **I tuoi diritti.** Puoi chiedere di accedere ai tuoi dati, correggerli, cancellarli, limitarne l'uso, riceverli in un formato leggibile (portabilità) e opporti al trattamento. Se il trattamento si basa sul consenso, puoi ritirarlo quando vuoi. Scrivi a [email].
8. **Reclamo.** Puoi fare reclamo al Garante per la protezione dei dati personali ([garanteprivacy.it](https://www.garanteprivacy.it)).
9. **Obbligo di fornire i dati.** L'email serve per accedere: senza, non puoi usare la beta. Gli altri dati li inserisci tu, quando servono a un test.
10. **Decisioni automatizzate.** Campione produce stime con clienti simulati dall'intelligenza artificiale. Le stime riguardano prodotti, non persone, e non prendono decisioni che ti riguardano.

## 5. Da fare prima della beta

- [ ] Chiarire o escludere Amazon Reviews 2023 e M5 per l'uso commerciale.
- [ ] Rileggere sulle pagine originali le fonti marcate "da verificare" (regole Kaggle M5, condizioni d'uso Amazon.it, versione CC BY-SA delle foto Open Food Facts).
- [ ] INF-04: impostare `fra1` su Vercel e la regione EU su Railway, poi decidere il piano Vercel in base al DPA.
- [ ] MOT-01: scegliere un provider dei modelli con trattamento in UE, o con DPA e clausole standard, e senza uso dei dati per l'allenamento.
- [ ] APP-01: scegliere il servizio di accesso e la regione.
- [ ] Completare l'informativa (titolare, conservazione, basi giuridiche) e farla rivedere.
- [ ] Mostrare la citazione Istat nell'interfaccia o nel report (REP-01).
- [ ] Dire nell'import CSV dello step 6 che il file non deve contenere dati personali (S6-01).
