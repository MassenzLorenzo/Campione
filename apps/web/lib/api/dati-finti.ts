/**
 * Dati finti per ogni step, con i tipi del contratto API (CTR-01).
 * Servono a sviluppare le UI senza avviare l'API, finché le issue degli step
 * non implementano gli endpoint. Sono INVENTATI: non vengono dal motore né da
 * Istat. Il prodotto e i numeri sono quelli della demo di DES-01 (#5).
 *
 * Se uno schema cambia e i tipi vengono rigenerati, `tsc` segnala qui i campi
 * da aggiornare.
 */

import type {
  Affidabilita,
  Percentuale,
  Review,
  RisultatoCompreresti,
  RisultatoMargini,
  RisultatoPricing,
  RunSimulazione,
  Scenario,
  Target,
  Test,
} from "./tipi";

const affidabilitaMedia: Affidabilita = { livello: "media", punteggio: 6 };

function percentuale(valore: number, min: number, max: number): Percentuale {
  return { valore, intervallo: { min, max }, affidabilita: affidabilitaMedia };
}

function runFinita(id: string, tipo: RunSimulazione["tipo"]): RunSimulazione {
  return {
    id,
    tipo,
    stato: "completata",
    avanzamento: 100,
    errore: null,
    seed: 42,
    modello: "finto",
    versione_prompt: "finto-v0",
    costo_eur: 0,
  };
}

// Step 1 · Descrivi il prodotto

export const testFinto = {
  id: "test-demo",
  step_corrente: 7,
  prezzo_scelto: 14,
  prodotto: {
    id: "prodotto-demo",
    nome: "Crema mani al fico",
    categoria: "beauty",
    descrizione:
      "Crema mani nutriente con estratto di fico e burro di karité. Si assorbe in fretta e non unge.",
    confezione: "Tubetto in alluminio da 75 ml, in astuccio di carta riciclata",
    prezzo_indicativo: 14,
    canale_vendita: "e-commerce del brand",
    immagine_url: null,
  },
} satisfies Test;

// Step 2 · Scegli il target

// Numeri calcolati con motore/target.py (200 profili dentro il target, dati Istat di
// DAT-01), per il target 35–54 anni: non sono inventati.
export const targetFinto = {
  fasce_eta: ["35-44", "45-54"],
  sessi: [],
  ripartizioni: [],
  quinti_reddito: [],
  profili_totali: 200,
  per_eta: [
    { etichetta: "35–44 anni", profili: 87 },
    { etichetta: "45–54 anni", profili: 113 },
  ],
  per_area: [
    { etichetta: "Nord-ovest", profili: 54 },
    { etichetta: "Nord-est", profili: 39 },
    { etichetta: "Centro", profili: 40 },
    { etichetta: "Sud", profili: 45 },
    { etichetta: "Isole", profili: 22 },
  ],
  persone: 15916412,
  quota_italiani: 34.9,
} satisfies Target;

// Step 3 · Pricing

export const pricingFinto = {
  run: runFinita("run-prezzo-demo", "prezzo"),
  curva: [
    { prezzo: 8, si: percentuale(63, 57, 69) },
    { prezzo: 10, si: percentuale(58, 52, 64) },
    { prezzo: 12, si: percentuale(51, 45, 57) },
    { prezzo: 14, si: percentuale(42, 36, 48) },
    { prezzo: 16, si: percentuale(32, 26, 38) },
    { prezzo: 18, si: percentuale(24, 19, 30) },
    { prezzo: 20, si: percentuale(18, 13, 23) },
    { prezzo: 22, si: percentuale(13, 9, 18) },
  ],
  fascia_consigliata: { da: 12, a: 15 },
  per_eta: [
    { fascia_eta: "35-44", prezzo_consigliato: 13 },
    { fascia_eta: "45-54", prezzo_consigliato: 15 },
  ],
  affidabilita: affidabilitaMedia,
} satisfies RisultatoPricing;

// Step 4 · Lo compreresti?

export const comprerestiFinto = {
  run: runFinita("run-compreresti-demo", "compreresti"),
  prezzo: 14,
  si: percentuale(42, 36, 48),
  forse: percentuale(31, 25, 37),
  no: percentuale(27, 21, 33),
  distribuzione: [0.12, 0.15, 0.31, 0.25, 0.17],
  per_segmento: [
    {
      segmento: "35–44 anni",
      si: percentuale(46, 37, 55),
      forse: percentuale(30, 22, 38),
      no: percentuale(24, 16, 32),
    },
    {
      segmento: "45–54 anni",
      si: percentuale(40, 33, 47),
      forse: percentuale(32, 25, 39),
      no: percentuale(28, 21, 35),
    },
  ],
  commenti: [
    {
      risposta: "si",
      profilo: "Donna, 36 anni, Nord",
      testo: "Il tubetto in alluminio mi piace, la terrei in borsa. A questo prezzo la comprerei.",
    },
    {
      risposta: "forse",
      profilo: "Donna, 52 anni, Centro",
      testo:
        "Il profumo di fico mi incuriosisce, ma 14 € per una crema mani sono tanti. La proverei in offerta.",
    },
    {
      risposta: "no",
      profilo: "Uomo, 45 anni, Sud",
      testo: "Uso già una crema della farmacia che costa la metà.",
    },
  ],
} satisfies RisultatoCompreresti;

// Step 5 · Quanto ci guadagni?
// Come nella demo di DES-01: commissioni 5%, IVA lasciata a 0 per tenere i conti semplici.
// Margine = prezzo × 0,95 − costo: 9,80 € (9,30–10,30 con costo tra 3 e 4 €).
// Guadagno = margine × pezzi − 4.000 €: l'intervallo combina costo e pezzi.

export const marginiFinti = {
  prezzo: 14,
  costi: {
    costo_unitario: 3.5,
    costo_unitario_intervallo: { min: 3, max: 4 },
    iva_percento: 0,
    commissioni_percento: 5,
    spedizione: 0,
    costi_lancio: 4000,
  },
  margine_per_pezzo: { valore: 9.8, intervallo: { min: 9.3, max: 10.3 } },
  margine_percento: { valore: 70, intervallo: { min: 66, max: 74 } },
  pareggio_pezzi: { valore: 409, intervallo: { min: 389, max: 431 } },
  scenari_volume: [
    {
      nome: "prudente",
      pezzi: { valore: 500, intervallo: { min: 400, max: 600 } },
      guadagno: { valore: 900, intervallo: { min: -280, max: 2180 } },
      affidabilita: affidabilitaMedia,
    },
    {
      nome: "base",
      pezzi: { valore: 1000, intervallo: { min: 800, max: 1200 } },
      guadagno: { valore: 5800, intervallo: { min: 3440, max: 8360 } },
      affidabilita: affidabilitaMedia,
    },
    {
      nome: "ottimista",
      pezzi: { valore: 1500, intervallo: { min: 1200, max: 1800 } },
      guadagno: { valore: 10700, intervallo: { min: 7160, max: 14540 } },
      affidabilita: affidabilitaMedia,
    },
  ],
} satisfies RisultatoMargini;

// Step 7 · Rivedi e decidi
// Pareggio degli scenari = 4.000 € / margine, arrotondato per eccesso, con costo tra 3 e 4 €.

export const reviewFinta = {
  prezzo: 14,
  si: percentuale(42, 36, 48),
  margine_per_pezzo: { valore: 9.8, intervallo: { min: 9.3, max: 10.3 } },
  pareggio_pezzi: { valore: 409, intervallo: { min: 389, max: 431 } },
  affidabilita: affidabilitaMedia,
  verdetto: "modifica",
  motivo:
    "Il prodotto piace: a 14 € il 42% dei clienti simulati lo comprerebbe. Molti dei no però parlano del prezzo, e a 12 € i sì salgono al 51%. Prima di produrre, prova lo scenario B con persone vere.",
} satisfies Review;

export const scenariFinti = [
  {
    id: "a",
    nome: "Scenario A",
    descrizione: "Tubetto da 75 ml, 35–54 anni",
    prezzo: 14,
    si: percentuale(42, 36, 48),
    pareggio_pezzi: { valore: 409, intervallo: { min: 389, max: 431 } },
    attuale: true,
  },
  {
    id: "b",
    nome: "Scenario B",
    descrizione: "Tubetto da 75 ml, 35–54 anni",
    prezzo: 12,
    si: percentuale(51, 45, 57),
    pareggio_pezzi: { valore: 507, intervallo: { min: 477, max: 541 } },
    attuale: false,
  },
  {
    id: "c",
    nome: "Scenario C",
    descrizione: "Tubetto da 75 ml, solo 45–54 anni",
    prezzo: 16,
    si: { valore: 35, intervallo: { min: 28, max: 42 }, affidabilita: { livello: "bassa", punteggio: 3 } },
    pareggio_pezzi: { valore: 342, intervallo: { min: 328, max: 358 } },
    attuale: false,
  },
] satisfies Scenario[];
