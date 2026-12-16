# Questionario per le persone della rete (VAL-01)

Testo da copiare in un Google Form. Il metodo è in `README.md`.

Durata prevista: circa 10 minuti con 6 prodotti. Da verificare nella prova con 2 persone.

## Impostazioni del Google Form

- **Non raccogliere gli indirizzi email** (Impostazioni → Risposte → Raccogli indirizzi email: *Non raccogliere*).
- **Non chiedere l'accesso a Google** e non limitare a una risposta per persona: entrambe le opzioni richiedono l'account.
- **Una sezione per prodotto**, così la persona vede una scheda alla volta.
- **Due versioni del modulo**: A con i prodotti in ordine 01, 03, 04, 05, 06, 07; B in ordine inverso 07, 06, 05, 04, 03, 01. Si mandano in modo alterno e si annota nel foglio delle risposte quale versione è. prodotto-02 è escluso (vedi `README.md`).
- Nessuna domanda chiede nome, email, telefono o altri dati che identificano la persona.

---

## Testo del modulo

### Introduzione

> **Ci aiuti a capire quali prodotti piacciono?**
>
> Stiamo provando un nuovo strumento e ci serve il parere di persone vere. Ti mostreremo alcuni prodotti, uno alla volta. Per ognuno ti chiediamo cosa ne pensi e se lo compreresti.
>
> Ci vogliono circa 10 minuti. Il questionario è anonimo: non ti chiediamo nome né email. Le risposte servono solo a confrontarle con il nostro strumento.
>
> Non ci sono risposte giuste o sbagliate: rispondi come se trovassi il prodotto mentre fai la spesa o navighi online.

### Sezione 1 · Su di te

**1. Quanti anni hai?** *(obbligatoria, scelta singola)*
- 18–24
- 25–34
- 35–44
- 45–54
- 55–64
- 65 o più

**2. In quale zona d'Italia vivi?** *(obbligatoria, scelta singola)*
- Nord-ovest (Piemonte, Valle d'Aosta, Liguria, Lombardia)
- Nord-est (Trentino-Alto Adige, Veneto, Friuli-Venezia Giulia, Emilia-Romagna)
- Centro (Toscana, Umbria, Marche, Lazio)
- Sud (Abruzzo, Molise, Campania, Puglia, Basilicata, Calabria)
- Isole (Sicilia, Sardegna)
- Vivo all'estero

**3. Quanto spesso compri creme idratanti per il viso?** *(obbligatoria, scelta singola)*
- Almeno una volta al mese
- Qualche volta all'anno
- Raramente
- Mai

### Sezioni 2–7 · Un prodotto per sezione

Ripetere questa sezione per ognuno dei 6 prodotti in `prodotti/`, copiando i dati dalla scheda `prodotto-NN.json`. Il titolo della sezione è solo "Prodotto 1", "Prodotto 2" e così via, nell'ordine della versione del modulo.

> **Prodotto [N]**
>
> **[nome]**
> [descrizione]
>
> Confezione: [confezione]
> Prezzo: [prezzo_indicativo] €
> Dove si compra: [canale_vendita]

Nessuna immagine: il motore riceve solo il testo della scheda, quindi anche le persone vedono solo il testo. Il prezzo si scrive con la virgola e due decimali (es. `9,10 €`).

Nei titoli delle tre domande compare il nome del prodotto. Così nel foglio delle risposte ogni colonna dice a quale prodotto si riferisce, anche se le versioni A e B hanno un ordine diverso.

**a. Cosa ne pensi di «[nome]»? Lo compreresti? Perché sì o perché no?** *(obbligatoria, paragrafo, almeno 20 caratteri)*

Testo di aiuto sotto la domanda: *Scrivi liberamente, anche solo due o tre frasi.*
Messaggio se il testo è troppo corto: *Scrivi almeno una frase: ci interessa il perché.*

**b. Quanto è probabile che tu compri «[nome]»?** *(obbligatoria, scelta singola)*
- 1 · Sicuramente no
- 2 · Probabilmente no
- 3 · Non so
- 4 · Probabilmente sì
- 5 · Sicuramente sì

**c. Conoscevi già «[nome]»?** *(obbligatoria, scelta singola)*
- Sì, l'ho comprato
- Sì, lo conosco ma non l'ho mai comprato
- No

La domanda **a** viene sempre prima della **b**: prima il commento libero, poi il voto. La domanda **c** viene dopo, per non influenzare le prime due.

### Chiusura

> **Grazie!**
>
> Le tue risposte ci aiutano a capire se il nostro strumento ragiona come le persone vere.

---

## Note per chi prepara il modulo

- Il testo della scheda deve essere **identico** a quello dato al motore: niente aggettivi in più e niente immagini.
- Le etichette 1–5 della domanda **b** sono la scala per le persone. Le frasi di riferimento dell'ADR 0003 servono solo al motore per convertire i commenti in voto. Il voto dato dalla persona serve anche a verificare quella conversione (ADR 0003, "Conseguenze").
- Prima dell'invio, sostituire tutti i segnaposto tra parentesi quadre.

## Checklist per la prova con 2 persone

Far compilare il modulo a 2 persone (non del team, se possibile) e annotare per ciascuna:

- [ ] Tempo impiegato (minuti)
- [ ] Domande o parole che non erano chiare
- [ ] Se il commento libero è stato scritto davvero o lasciato a una parola
- [ ] Se le schede prodotto bastavano per farsi un'idea
- [ ] Problemi tecnici del modulo (sezioni, obbligatorietà, immagini)
- [ ] Che nel foglio delle risposte non compaiano nome né email

Dopo la prova si corregge il modulo, si cancellano le 2 risposte di prova dal foglio e si annota qui sotto la data della prova.

**Moduli creati il:** 2026-12-16. Sono due Google Form, A e B, ognuno con il suo foglio delle risposte, e sono stati verificati con una risposta di prova poi cancellata.

I link **non sono nel repo**, perché il repo è pubblico: chiunque potrebbe compilare il modulo e sporcare i dati. Li ha chi ha creato i moduli e vanno condivisi solo nel canale del team.

**Prova con 2 persone:** non fatta. Il 2026-12-16 Lorenzo ha accettato di toglierla dai criteri della issue #10; c'è solo la prova tecnica descritta sopra.

**Consigliato al suo posto:** mandare prima il link a 2 sole persone, una per versione, e leggere le loro risposte prima di mandarlo alle altre. Se i commenti sono vuoti o qualcosa non si capisce, si corregge il modulo prima di continuare.
