---
description: Lavora su una issue di Campione, dal piano alla PR in bozza
argument-hint: <numero della issue>
---

Lavora sulla issue #$ARGUMENTS del repo.

1. Esegui `gh issue view $ARGUMENTS` e leggi tutto: contesto, cose da fare, criteri "Fatto quando", dipendenze e la sezione "Prompt per Claude Code". Quel prompt è il compito: seguilo.
2. Leggi CLAUDE.md e i documenti citati nella issue.
3. Per ogni issue in "Dipende da", controlla con `gh issue view` che sia chiusa. Se una è aperta, fermati e dimmelo: decidiamo insieme se andare avanti con dati finti.
4. Aggiorna `main` (`git checkout main && git pull`) e crea il branch indicato nel prompt.
5. Mostrami un piano breve: file da creare o modificare, test da scrivere, dubbi. **Aspetta il mio ok.**
6. Implementa a piccoli passi, con commit chiari. Scrivi i test insieme al codice.
7. Esegui lint, controllo dei tipi e test della parte toccata finché sono verdi.
8. Esegui i controlli di `/prepara-review`.
9. Fai push del branch e apri la PR in bozza con `gh pr create --draft`, compilando il modello della PR e scrivendo `Closes #$ARGUMENTS` (GitHub riconosce solo le parole inglesi), oppure `Parte di #$ARGUMENTS` se la PR non soddisfa tutti i criteri "Fatto quando".
10. Riassumi cosa hai fatto, cosa resta aperto e cosa deve controllare Lorenzo nella review.
