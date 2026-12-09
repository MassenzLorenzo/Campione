# 0002 · Sviluppo con Claude Code e review unica

- **Data:** 2026-12-09
- **Stato:** accettata
- **Chi decide:** Lorenzo

## Contesto
Il prototipo è scritto interamente con Claude Code da un team di dimensione variabile. Il codice generato è veloce da produrre ma può uscire dal perimetro, aggiungere dipendenze inutili o contenere test che non verificano nulla.

## Decisione
- Ogni issue contiene un **prompt per Claude Code**: è parte della Definition of Ready.
- `CLAUDE.md` contiene le regole valide per tutte le task; i comandi `/lavora-issue` e `/prepara-review` in `.claude/commands` rendono uguale il modo di lavorare di tutti.
- **Lorenzo fa la review e il merge di tutte le PR**, impostato con CODEOWNERS.
- Limite a testa: 1 task in corso e 1 PR in review.

## Conseguenze
- Le prestazioni del team dipendono dalla velocità della review: Lorenzo dedica un momento fisso al giorno alle PR.
- Le PR devono restare piccole e ben descritte.
- Se la review diventa il collo di bottiglia per più di una settimana, si valuta un secondo revisore per le PR solo frontend.
