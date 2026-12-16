# 0008 · Test dei componenti React con Testing Library

- **Data:** 2026-12-16
- **Stato:** proposta
- **Chi decide:** Lorenzo, nella review di QA-02 (#74)
- **Aggiorna:** 0004, nella parte sui test del web (lo stile resta com'è)

## Contesto
L'ADR 0004 ha scelto Vitest solo sulle funzioni pure in `apps/web/lib/`, con i componenti "controllati a vista finché non serve Testing Library".

Con lo step 1 è servito. Il bug del salvataggio automatico trovato nella review di #64 stava nel componente `components/percorso/step-prodotto.tsx`: una modifica fatta durante il salvataggio veniva segnata come salvata e la bozza del browser si cancellava. Il bug nasceva dall'ordine tra effetti, timer e risposte del server, che una funzione pura da sola non vede. È stato trovato solo in review, confermato a mano con Playwright e corretto in #69.

Gli step 3, 4, 5 e 7 avranno altri componenti con stato: grafici, scelta del prezzo, risultati che arrivano da un job in background.

## Opzioni considerate
1. Restare sulle sole funzioni pure e spostare in `lib/` più logica possibile. Costa poco, ma l'ordine tra effetti e risposte resta scoperto.
2. **Testing Library + jsdom** per i componenti con stato o effetti, accanto ai test di `lib/`. Un DOM simulato, veloce, nella stessa `npm test`.
3. Test end-to-end con Playwright su app, API e database veri. Copre tutto, ma è lento, serve Postgres e c'è già QA-01 (#34) per il percorso completo.

## Decisione
Opzione 2. I test di componente si chiamano `*.test.tsx` e girano in jsdom. I test di `lib/` restano `*.test.ts` in ambiente node. Vitest li separa con due progetti in `apps/web/vitest.config.mts`.

## Conseguenze
- Nuove dipendenze di sviluppo: `@testing-library/react`, `@testing-library/dom`, `jsdom`. Nessuna dipendenza di produzione.
- Si testano i componenti con stato o effetti (salvataggi, timer, dati che arrivano dal server). I componenti solo di presentazione si controllano ancora a vista.
- Le server action si passano ai componenti come funzioni finte: nessuna rete e nessun modello vero nei test.
- La logica che si può estrarre va comunque in `lib/`: è più semplice da testare.
- La CI non cambia: `npm test` esegue entrambi i progetti.
- Da rivedere se i test di componente diventano lenti o fragili. In quel caso si torna a spostare logica in `lib/`.
