# Campione

Simulatore di clienti con l'AI: aiuta brand food e beauty italiani a capire se un prodotto nuovo venderà, a quale prezzo e con quale margine, prima di produrlo. Questo repo contiene il **prototipo**, sviluppato con Claude Code in 4 sprint.

- Contesto del prodotto: `docs/contesto-progetto.md`
- Flusso in 8 step: `docs/flusso-utente.md`
- Architettura: `docs/architettura.md`
- Decisioni prese: `docs/decisions/`
- Come lavoriamo: `CONTRIBUTING.md`
- Istruzioni per Claude Code: `CLAUDE.md`

L'avvio in locale dell'app sarà descritto qui quando la issue INF-01 sarà unita.

---

## Mettere il kit su GitHub (una volta sola)

### 0. Cosa serve sul computer
- `git` e la [GitHub CLI](https://cli.github.com) (`gh`)
- Python 3.9 o successivo (solo per lo script di setup)

### 1. Scegli dove vive il repo
La review obbligatoria di Lorenzo si impone proteggendo il branch `main`. Su GitHub gratuito questo funziona solo sui repo **pubblici**; sui privati serve un piano a pagamento.

| Opzione | Protezione di `main` | Note |
|---|---|---|
| Repo privato sull'account personale di Lorenzo con GitHub Pro | Sì | GitHub Pro è incluso nel GitHub Student Developer Pack, se si è idonei. I membri del team si invitano come collaboratori |
| Repo pubblico in un'organizzazione gratuita | Sì | Codice e task visibili a chiunque |
| Repo privato in un'organizzazione gratuita | No | La review di Lorenzo resta una regola di squadra, non un blocco tecnico |

### 2. Collega la GitHub CLI al tuo account
```bash
gh auth login                            # scegli GitHub.com, HTTPS, accesso dal browser
gh auth refresh -s project               # permesso per creare il Project
```

### 3. Metti il tuo utente in CODEOWNERS
Scompatta lo zip e apri `.github/CODEOWNERS` con un editor di testo. Sostituisci `@SOSTITUISCI-CON-IL-TUO-UTENTE` con il tuo nome utente GitHub, preceduto da `@`.

Le cartelle `.github` e `.claude` iniziano con un punto e il Finder o Esplora risorse le nasconde. Per vederle: `ls -a` nel terminale, oppure `Cmd + Shift + .` nel Finder.

### 4. Crea il repo e carica i file, dal terminale
Non usare il caricamento dal browser: le cartelle che iniziano con il punto spesso non vengono caricate.

```bash
cd campione-kickoff                      # la cartella dello zip scompattato
git init -b main
git add .
git commit -m "Kit di avvio del prototipo"
gh repo create campione --private --source=. --push
```
Per un repo pubblico usa `--public`. Per crearlo in un'organizzazione scrivi `NOME-ORG/campione` al posto di `campione`. Su Windows, nei comandi seguenti usa `python` al posto di `python3`.

### 5. Crea issue, sprint e board
`PROPRIETARIO` è il tuo nome utente o il nome dell'organizzazione.
```bash
# prova: mostra cosa farebbe, senza toccare GitHub
python3 setup/setup_github.py --repo PROPRIETARIO/campione \
  --start 2026-12-14 --salta 2026-12-21,2026-12-28 --dry-run

# esecuzione vera (si può rilanciare senza creare doppioni)
python3 setup/setup_github.py --repo PROPRIETARIO/campione \
  --start 2026-12-14 --salta 2026-12-21,2026-12-28
```
Lo script crea etichette, 4 milestone (una per sprint), 38 issue con il prompt per Claude Code e il Project "Campione · Prototipo" con i campi Priorità, Dimensione, Sprint, Step e Area.

### 6. Completa il Project (2 minuti, a mano)
- Nel campo **Status** aggiungi le colonne `Pronta` e `In review`, così la board è: Todo → Pronta → In Progress → In review → Done.
- Crea tre viste: Board per Status filtrata sullo sprint corrente, Tabella raggruppata per Step, "Mie" filtrata su assegnatario.
- Sposta in `Pronta` le task dello sprint 1 senza dipendenze: INF-01, DES-01, RIC-01, VAL-01.

### 7. Proteggi `main` (se l'opzione scelta lo permette)
In **Settings → Branches → Add branch protection rule**, nome del branch `main`:
- Require a pull request before merging, con 1 approvazione
- Require review from Code Owners
- dopo che la issue INF-02 (CI) è unita: Require status checks to pass

In **Settings → General → Pull Requests** lascia attivo solo **Allow squash merging**.

### 8. Invita il team
**Settings → Collaborators** (o i membri dell'organizzazione) con permesso di scrittura. Ognuno poi:
```bash
gh repo clone PROPRIETARIO/campione
cd campione
claude                                   # avvia Claude Code nella radice del repo
/lavora-issue 1                          # numero della issue presa dalla colonna Pronta
```
