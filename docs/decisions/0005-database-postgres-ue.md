# 0005 · Database Postgres gestito in UE: Neon o Supabase

- **Data:** 2026-12-16
- **Stato:** accettata (16 dicembre 2026)
- **Chi ha deciso:** Lorenzo

## Contesto
L'API (FastAPI, Railway in UE) ha bisogno di un Postgres gestito per l'anteprima (INF-04) e per la demo. Vincoli: dati in UE, budget quasi zero, nessuno che faccia da amministratore del database. L'ADR 0001 indica Neon o Supabase con piano gratuito. Il codice non dipende dalla scelta: legge solo `DATABASE_URL`, e `config.py` accetta l'indirizzo `postgresql://` che danno entrambi.

Dati verificati sui siti ufficiali il 16 dicembre 2026. I piani gratuiti cambiano spesso: ricontrollarli prima di creare il progetto.

## Opzioni considerate

### 1. Neon
- Regione UE: AWS Europe Frankfurt (`aws-eu-central-1`). La regione si sceglie alla creazione e non si cambia più. ([regioni](https://neon.com/docs/introduction/regions), [dati in UE](https://neon.com/faqs/keep-postgres-data-eu-neon))
- Piano gratuito: 1 GB di storage per progetto, 100 CU-ore di calcolo al mese per progetto, 5 GB di traffico in uscita, 10 branch per progetto. Sopra i limiti non addebita costi: blocca le scritture (storage) o sospende il calcolo fino al mese dopo. ([limiti del piano gratuito](https://neon.com/faqs/free-plan-limits-and-quotas), [piani](https://neon.com/docs/introduction/plans))
- Il calcolo si sospende dopo 5 minuti di inattività e riparte alla prima connessione: la prima richiesta dopo una pausa è più lenta.
- Pro: solo Postgres, cioè quello che ci serve. I branch del database possono dare un database separato a ogni anteprima delle PR.
- Contro: niente autenticazione inclusa (APP-01 dovrà sceglierne una a parte).

### 2. Supabase
- Regione UE: Central EU Frankfurt (`eu-central-1`). Postgres, Auth e Storage restano nella regione scelta, che non si cambia più. ([regioni](https://supabase.com/docs/guides/platform/regions), [pagina regioni](https://supabase.com/regions))
- Piano gratuito: 500 MB di database per progetto, disco fisso da 2 GB, 2 progetti attivi per organizzazione. ([prezzi](https://supabase.com/pricing), [dimensione del database](https://supabase.com/docs/guides/platform/database-size))
- **I progetti gratuiti vanno in pausa dopo una settimana senza attività**, con un'email di avviso prima. I dati restano, ma bisogna riattivare il progetto a mano. ([pausa dei progetti](https://supabase.com/kb/faqs/platform/free-project-pausing))
- Pro: include autenticazione via email, che potrebbe servire ad APP-01 (#11).
- Contro: la pausa dopo una settimana è un rischio concreto durante le vacanze di Natale e tra una demo e l'altra. Porta con sé servizi che oggi non usiamo.

### Non valutato
Il Postgres di Railway, nello stesso posto dell'API: non ho verificato prezzi e regioni. Da guardare solo se le due opzioni sopra creano problemi.

## Decisione
**Neon, regione AWS Frankfurt (`aws-eu-central-1`).** Serve solo Postgres, il piano gratuito basta per il prototipo e non va in pausa per una settimana di inattività.

## Conseguenze
- Lorenzo crea il progetto Neon in `aws-eu-central-1` e mette `DATABASE_URL` nelle variabili di Railway (INF-04), mai nel repo. L'indirizzo che dà Neon finisce con parametri come `?sslmode=require`: vanno lasciati, `config.py` cambia solo il prefisso e li conserva.
- Le migrazioni in remoto si lanciano con `uv run alembic upgrade head`, con `DATABASE_URL` che punta a Neon.
- La prima richiesta dopo qualche minuto di pausa è più lenta: va bene per il prototipo, non per una beta pubblica.
- Da rivedere se lo storage supera 1 GB (per esempio con molte risposte simulate salvate) o se APP-01 sceglie Supabase Auth.
