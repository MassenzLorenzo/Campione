# 0006 · Indice di affidabilità v0: stabilità tra ripetizioni

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo

## Contesto
La regola 5 di CLAUDE.md chiede che ogni percentuale mostrata abbia un intervallo e un indice di affidabilità (alta, media, bassa, con un punteggio da 0 a 10 che il web disegna come tacche). Per ora non abbiamo risposte di persone vere con cui confrontare i clienti simulati: la calibrazione arriva con VAL-03. La v0 può misurare solo quanto il risultato è **stabile**: quanto cambia se si ripete la simulazione e se si pescano clienti diversi dallo stesso panel.

Ogni profilo risponde con una distribuzione sui voti 1–5 (metodo SSR, ADR 0003); sì = voti 4 e 5, forse = 3, no = 1 e 2. Un test ha 200 profili (S2-01), ma i segmenti per età o area ne hanno molti meno (da 13 a 41 con il target di esempio).

## Opzioni considerate
1. **Margine binomiale** (1,96 × √(p(1−p)/n)). Semplice, ma tratta ogni profilo come un sì o un no secco e ignora che la simulazione stessa cambia da un seed all'altro.
2. **Solo ripetizioni** (min e max di 3 seed). Misura la variabilità del modello, ma con 3 numeri l'intervallo è poco stabile e ignora quanti clienti ci sono.
3. **Bootstrap sui profili mescolato alle 3 ripetizioni.** Tiene conto di tutte e due le fonti di variabilità con un solo calcolo, senza librerie in più.

## Decisione
Usiamo l'opzione 3, implementata in `apps/api/motore/affidabilita.py`.

**Intervallo** (per sì, forse e no):
- ogni run fa 3 ripetizioni con seed `s`, `s+1`, `s+2`;
- il valore è la media delle 3 ripetizioni;
- si fanno 1000 giri di bootstrap: a ogni giro si sceglie una ripetizione a caso e si ripescano i suoi profili con reimmissione; l'intervallo va dal 2,5° al 97,5° percentile (95%). Se il valore cadesse fuori, l'intervallo si allarga fino a contenerlo;
- il bootstrap usa il seed della run, quindi stesso input e stesso seed danno lo stesso intervallo.

**Indice** (uno per gruppo sì/forse/no, uguale per le tre percentuali):
- `A` = ampiezza dell'intervallo più largo tra sì, forse e no, in punti percentuali;
- punteggio = (100 − 3·A) / 10, arrotondato per difetto a un decimale, tra 0 e 10;
- tetto per i pochi profili: con meno di 100 profili il punteggio non supera 6, con meno di 30 non supera 3 (sotto i 30 profili il bootstrap sottostima l'incertezza);
- livello: **alta** da 7 in su, **media** da 4 a 6,9, **bassa** sotto 4.

In parole: alta se l'intervallo più largo non supera 10 punti (±5) e ci sono almeno 100 profili; media se non supera 20 punti (±10) e ci sono almeno 30 profili; bassa negli altri casi.

Prova con distribuzioni inventate (non sono dati veri, servono solo a vedere l'ordine di grandezza): l'intervallo più largo è di circa 5–6 punti con 200 profili (alta), 12–13 con 41 (media, per il tetto), 20–22 con 13 (bassa). Il calcolo richiede meno di 0,1 secondi.

**Testo per l'utente** (in `apps/web/lib/affidabilita.ts`):
- cosa misura: «L'affidabilità dice quanto il risultato resta uguale ripetendo la simulazione e con clienti simulati diversi. Non dice quanto è vicino a quello che farebbero le persone vere: i clienti simulati sono più ottimisti.»
- alta: «Ripetendo la simulazione il risultato cambia di pochi punti e i clienti simulati sono abbastanza.»
- media: «Ripetendo la simulazione il risultato cambia di qualche punto, o i clienti simulati sono pochi: prendilo come un'indicazione.»
- bassa: «Il risultato cambia molto da una ripetizione all'altra, o i clienti simulati sono troppo pochi: non usarlo da solo per decidere.»

## Conseguenze
- Ogni percentuale di "Lo compreresti?" ha intervallo e indice: MOT-02 chiama `stima_si_forse_no` per il totale e per ogni segmento, e `si_forse_no_da_motore` (in `schemas/compreresti.py`) la porta nel contratto.
- Ogni run costa 3 volte una simulazione singola: va considerato nel budget di MOT-02.
- L'intervallo misura la stabilità, non l'errore rispetto alla realtà: un risultato stabile può essere sbagliato. Per questo l'interfaccia continua a dire che i clienti simulati sono ottimisti (regola 6).
- Le soglie (10 e 20 punti, 30 e 100 profili) sono una scelta ragionevole, non misurata: vanno riviste con VAL-03 quando avremo risposte vere da confrontare. Anche il pricing (step 5) potrà usare `indice()` con le sue ampiezze.
