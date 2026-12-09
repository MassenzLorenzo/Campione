---
description: Controlla il branch prima di chiedere la review a Lorenzo
---

Rivedi il lavoro di questo branch come farebbe un revisore severo, prima che lo veda Lorenzo.

1. Guarda le differenze con `git diff main...HEAD --stat` e poi nel dettaglio.
2. Confronta con la issue (`gh issue view` sul numero nel nome del branch o nella PR): ogni criterio "Fatto quando" è soddisfatto? C'è codice fuori perimetro?
3. Cerca i problemi tipici del codice generato:
   - funzioni, file o dipendenze aggiunti ma non usati;
   - codice di debug, `print`, `console.log`, TODO senza issue;
   - test che non verificano niente di reale o che chiamano un modello vero;
   - numeri, fonti o dati inventati;
   - segreti, URL privati o dati personali nel codice;
   - migrazioni già unite modificate invece di crearne una nuova;
   - regole di lint o controlli disattivati.
4. Esegui lint, controllo dei tipi e test di `apps/api` e `apps/web` (comandi in CLAUDE.md).
5. Se la PR supera le ~400 righe cambiate (escluse le migrazioni generate), proponi come dividerla.
6. Correggi quello che trovi, poi compila nella PR le sezioni "Cosa cambia", "Come provarlo" e "Da guardare nella review".
7. Dimmi in 3 righe se la PR è pronta. Se sì, segnala la PR come pronta con `gh pr ready`.
