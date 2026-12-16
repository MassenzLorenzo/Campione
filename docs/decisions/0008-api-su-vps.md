# 0008 · L'API sul VPS di Lorenzo invece che su Railway

- **Data:** 2026-12-16
- **Stato:** accettata
- **Chi decide:** Lorenzo
- **Sostituisce:** la riga "Hosting su Railway in regione UE" dell'ADR 0001

## Contesto
INF-04 aveva preparato il deploy dell'API su Railway (PR #57). La prova gratuita di Railway è scaduta e il piano Hobby costa 5 dollari al mese. Il progetto per ora non può avere costi. Lorenzo ha già un VPS su Aruba Cloud con Docker e Caddy, che usa per altri servizi.

Verificato in SSH il 16/12/2026: Ubuntu 24.04, 2 CPU, 3,8 GB di RAM (circa 2 GB liberi con gli altri servizi), 21 GB di disco liberi, Docker e Docker Compose recenti, Caddy in Docker sulla rete `infrastruttura_default`.

## Opzioni considerate
1. **Railway Hobby**, circa 5 dollari al mese: tutto pronto, zero manutenzione. Scartata per il costo.
2. **VPS di Lorenzo**: costo zero, ma la manutenzione del server è nostra.
3. Altri servizi con un piano gratuito: non valutati, perché il VPS c'è già e l'immagine Docker è la stessa.

## Decisione
L'API gira sul VPS in un container Docker, dietro il Caddy già presente, all'indirizzo `https://campione-api.lorenzomassenz.com`.
- L'immagine è la stessa che la CI costruisce e prova (`apps/api/Dockerfile`). La pubblica GitHub Actions su GitHub Container Registry, gratis per i repo pubblici.
- Dopo ogni CI verde su `main`, GitHub Actions entra sul VPS con una chiave che può solo lanciare `deploy/vps/aggiorna.sh`. Lo script scarica l'immagine del commit, la avvia, controlla `/health` e, se l'API non risponde, rimette la versione di prima.
- L'API non apre porte sul server: la raggiunge solo Caddy, attraverso la sua rete Docker.
- I segreti (`DATABASE_URL` di Neon) stanno solo in `/opt/campione/api.env` sul server.
- Il database resta su Neon (ADR 0005): sul VPS non ci sono dati da salvare.

I passi sono in `docs/deploy.md`.

## Conseguenze
- **Costo zero**, ma aggiornamenti di sicurezza, riavvii e controllo del server sono a carico di Lorenzo. Se il VPS si ferma, si fermano API e sito.
- **La memoria è condivisa** con gli altri servizi del VPS: l'API ha un limite di 1 GB (`API_MEMORIA` in `.env`). Quando l'API caricherà il modello di embedding (circa 460 MB su disco, ADR 0003), va misurata la memoria vera e, se serve, alzato il limite o aggiunto swap.
- **L'utente di deploy è nel gruppo `docker`**, che sul server vale quanto `root`. Per questo la sua chiave può eseguire solo lo script di aggiornamento, che accetta come input soltanto un commit.
- **Il rollback è automatico solo per il codice.** All'avvio l'API applica le migrazioni: se una migrazione va a buon fine e poi l'API non risponde, si torna al codice di prima ma il database resta migrato. Finché le migrazioni aggiungono e non tolgono colonne, non è un problema.
- **Dati in UE:** il data center è DC1 di Aruba Cloud, da confermare nel pannello (si ritiene Arezzo, Italia). L'accordo sul trattamento dei dati con Aruba è da verificare (`docs/licenze-e-privacy.md`).
- **Da rivedere** quando ci sarà un budget, o se il VPS non regge le simulazioni con il modello di embedding.
