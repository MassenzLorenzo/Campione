# Come lavoriamo su Campione

Il team cambia dimensione da una settimana all'altra e il codice lo scrive Claude Code. Le regole qui sotto servono a tre cose: chiunque entri lunedì è utile entro un'ora, chi esce non lascia niente a metà, e ogni riga che entra in `main` è stata letta da Lorenzo.

## La board

`Todo → Pronta → In Progress → In review → Done`

- **Todo**: idea o task ancora da chiarire.
- **Pronta**: rispetta la *Definition of Ready* (sotto). Si prende solo da qui.
- **In Progress**: qualcuno ci lavora con Claude Code.
- **In review**: PR pronta, aspetta Lorenzo.
- **Done**: PR unita in `main` e criteri spuntati.

**Limite a testa: 1 task in In Progress e 1 in In review.** Se hai già una PR che aspetta, aiuta qualcuno o prepara la prossima task invece di aprirne un'altra.

### Definition of Ready
- Titolo `ID · cosa si ottiene`, contesto e criteri "Fatto quando" scritti.
- Sezione **Prompt per Claude Code** compilata.
- Dimensione S o M. Una L va divisa se si può.
- Le dipendenze sono in Done, oppure la task si può fare con dati finti.

### Definition of Done
- Criteri della issue spuntati.
- `/prepara-review` eseguito, CI verde, anteprima funzionante.
- PR approvata e unita da Lorenzo.
- Se si è presa una decisione che vale oltre la PR, c'è un ADR in `docs/decisions`.

## Come si lavora su una task
1. Prendi dalla colonna **Pronta** la task con priorità più alta (P0, poi P1, poi P2) dello sprint corrente. Assegnala a te e spostala in **In Progress**.
2. Apri Claude Code nella radice del repo e scrivi `/lavora-issue <numero>`. In alternativa incolla il prompt della issue.
3. Claude Code legge la issue e propone un piano: **leggilo davvero** prima di dare l'ok. Se il piano tocca file fuori dal perimetro, correggilo subito.
4. Segui il lavoro e prova tu il risultato in locale. Sei tu l'autore della PR, non Claude Code: devi saper spiegare cosa fa.
5. Prima di chiedere la review esegui `/prepara-review`, poi sposta la issue in **In review**.

Se una task è ferma da 2 giorni lavorativi, segnalalo nel canale e rimettila in Pronta con una nota su dove sei arrivato. Il branch resta: chi la riprende parte da lì.

## Review
- **Lorenzo fa la review di tutte le PR e fa il merge** (squash). È impostato in `.github/CODEOWNERS`.
- Lorenzo guarda le PR in un momento fisso ogni giorno lavorativo. Una PR che aspetta più di un giorno si segnala nel canale.
- La descrizione della PR dice dove guardare: scelte incerte, motore, calcoli. Più è chiara, più la review è veloce.
- Le PR piccole passano in fretta: sopra le ~400 righe, Claude Code propone come dividerle.
- I commenti della review si risolvono nello stesso branch, di nuovo con Claude Code ("risolvi i commenti della review sulla PR #N").
- Se Lorenzo è assente per più di 2 giorni, indica nel canale chi lo sostituisce.

## Priorità quando il team si restringe
- **P0**: serve per la demo, si fa anche in 2.
- **P1**: si fa se c'è capacità.
- **P2**: si taglia per prima.

Al planning del lunedì ognuno dice quanti giorni ha quella settimana. Se la somma non copre le P0 dello sprint, si spostano P1 e P2 allo sprint dopo **prima** di iniziare, non il venerdì.

## Settimana tipo
| Quando | Cosa | Durata |
|---|---|---|
| Lunedì | Planning: capacità di ognuno, obiettivo dello sprint, task in Pronta | 30 min |
| Ogni giorno | Aggiornamento scritto nel canale: fatto, faccio, bloccato | 2 min |
| Ogni giorno | Review delle PR in attesa (Lorenzo) | 30–60 min |
| Mercoledì | Controllo: l'obiettivo dello sprint è ancora raggiungibile? | 15 min |
| Venerdì | Demo dall'anteprima di `main`, poi retrospettiva | 45 min |

## Ruoli
- **Lorenzo**: review e merge di tutte le PR, custode delle decisioni sul motore.
- **Owner del backlog** (a rotazione): tiene la colonna Pronta piena per almeno una settimana di lavoro, con prompt scritti.
- **Ospite della demo** (a rotazione): prepara il venerdì e scrive 5 righe di resoconto.

Chi entra a metà progetto parte da una task con l'etichetta `buon primo task`.

## Scrivere una nuova task
Usa il modello **Task** delle issue. Il prompt per Claude Code deve dire: obiettivo, file o cartelle da toccare, comportamento atteso, test da scrivere, cosa non fare. Le regole generali stanno già in `CLAUDE.md`: non ripeterle.

## Codice
- `main` è sempre funzionante. Si lavora solo su branch e PR.
- Branch corti (1–3 giorni), un branch per issue, nome indicato nella issue.
- Segreti solo nelle variabili d'ambiente dei servizi. Il repo contiene `.env.example`, mai `.env`.
- Niente dati personali reali nel prototipo.
