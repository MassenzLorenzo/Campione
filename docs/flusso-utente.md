# Flusso utente

Flusso finale scelto con il Crazy 8 del 25 novembre 2026: 4 persone, 35 schede, 32 voti. Un percorso unico in 8 step, diviso in 4 fasi. Il codice della scheda indica il disegno vincente (lettera = persona, numero = scheda).

| Step | Fase | Scheda | Cosa fa l'utente | Cosa vede | Nel prototipo |
|---|---|---|---|---|---|
| 1 Descrivi il prodotto | Prepara | B1 | Inserisce nome, categoria, descrizione, confezione, prezzo indicativo | Come il prodotto verrà presentato ai clienti simulati | Funziona |
| 2 Scegli il target | Prepara | B2 | Sceglie fasce d'età, area, altri segmenti | Quanti profili e come sono distribuiti | Funziona |
| 3 Pricing | Simula | C5 | Lancia il test di prezzo e sceglie un prezzo | Curva intenzione-prezzo, fascia consigliata, differenze per età | Funziona |
| 4 Lo compreresti? | Simula | C6 | Lancia la simulazione | Percentuali sì/forse/no con affidabilità e commenti | Funziona |
| 5 Preview margini | Simula | D6 | Inserisce i costi | "Quanto ci guadagni?": margine, pareggio, scenari con banda d'errore | Funziona |
| 6 Persone vere | Verifica | D7 | Confronta con le risposte di persone reali | Simulati contro persone vere | Manuale: import CSV |
| 7 Review e scenari | Decidi | B7 | Rivede tutto, cambia parametri e confronta | Verdetto lancia / modifica / fermati e scenari affiancati | Funziona |
| 8 Dopo il lancio | Decidi | C11 | Inserisce le vendite reali | Vendite reali accanto alla stima | Manuale: inserimento a mano |

Dopo lo step 8 il ciclo ricomincia: ogni nuovo test rende il panel più preciso.

## Fuori dagli 8 step
- **Accesso, onboarding e dashboard (C1–C3)**: la cornice dell'app, non passaggi del test.
- **Crediti e pagamento**: da decidere se ogni simulazione e ogni intervista consuma crediti. Non nel prototipo.
- **Persone vere**: resta da decidere quante servono per ogni test (15 o 20).

## Priorità dalla votazione del 18 novembre 2026
Da sviluppare per primo: descrivi il prodotto, "Lo compreresti?", poi "lancia, modifica o fermati", con il test del prezzo nello stesso percorso. Per dare fiducia: il confronto tra clienti simulati e persone vere. Per dopo: previsioni di vendita e scorte, dove esistono già app affermate.

## Principi per l'interfaccia
- La prima schermata fa capire che si testa un prodotto **prima di produrlo**: Campione non è uno strumento di previsione delle scorte.
- Ogni numero ha il suo margine di errore visibile.
- I clienti simulati sono più ottimisti delle persone vere ed esagerano le differenze tra segmenti: l'interfaccia lo dice dove serve.
- Testi in italiano, semplici, per titolari di piccoli brand food e beauty.
