/**
 * Dati di esempio per la demo statica (DES-01). Sono inventati e la pagina lo
 * dice sempre: non vengono dal motore né da Istat. Un solo prodotto, con
 * numeri coerenti tra gli step: margini, pareggio e guadagni sono calcolati
 * a mano dagli stessi costi (prezzo 14 €, costo 3,50 €, commissioni 5%,
 * costi di lancio 4.000 €).
 */

import type { Affidabilita } from "@/lib/affidabilita";
import type { Intervallo } from "@/lib/formato";
import type { PuntoConBanda, SerieGrafico } from "@/lib/grafico";

export interface Opzione {
  etichetta: string;
  scelta: boolean;
}

export interface Percentuale {
  valore: number;
  intervallo: Intervallo;
}

// Step 1 · Descrivi il prodotto

export const prodotto = {
  nome: "Crema mani al fico",
  categorie: [
    { etichetta: "Cosmetica", scelta: true },
    { etichetta: "Alimentari", scelta: false },
    { etichetta: "Bevande", scelta: false },
    { etichetta: "Altro", scelta: false },
  ] satisfies Opzione[],
  descrizione:
    "Crema mani nutriente con estratto di fico e burro di karité. Si assorbe in fretta e non unge.",
  confezione: "Tubetto in alluminio da 75 ml, in astuccio di carta riciclata",
  prezzoIndicativo: 14,
};

// Step 2 · Scegli il target

export const target = {
  fasceEta: [
    { etichetta: "18–29", scelta: false },
    { etichetta: "30–39", scelta: true },
    { etichetta: "40–59", scelta: true },
    { etichetta: "60+", scelta: false },
  ] satisfies Opzione[],
  zone: [
    { etichetta: "Tutta Italia", scelta: true },
    { etichetta: "Nord", scelta: false },
    { etichetta: "Centro", scelta: false },
    { etichetta: "Sud e isole", scelta: false },
  ] satisfies Opzione[],
  generi: [
    { etichetta: "Tutti", scelta: true },
    { etichetta: "Donne", scelta: false },
    { etichetta: "Uomini", scelta: false },
  ] satisfies Opzione[],
  clientiSimulati: 200,
  perEta: [
    { etichetta: "30–39 anni", profili: 76, colore: "verde" },
    { etichetta: "40–59 anni", profili: 124, colore: "arancio" },
  ],
  perZona: [
    { etichetta: "Nord", profili: 92 },
    { etichetta: "Centro", profili: 40 },
    { etichetta: "Sud e isole", profili: 68 },
  ],
} as const;

// Step 3 · Trova il prezzo

/** Percentuale di clienti simulati che lo comprerebbero, a ogni prezzo. */
export const curvaPrezzo: readonly PuntoConBanda[] = [
  { x: 8, valore: 63, banda: [57, 69] },
  { x: 10, valore: 58, banda: [52, 64] },
  { x: 12, valore: 51, banda: [45, 57] },
  { x: 14, valore: 42, banda: [36, 48] },
  { x: 16, valore: 32, banda: [26, 38] },
  { x: 18, valore: 24, banda: [19, 30] },
  { x: 20, valore: 18, banda: [13, 23] },
  { x: 22, valore: 13, banda: [9, 18] },
];

export const prezzo = {
  fasciaConsigliata: { da: 12, a: 15 },
  scelto: 14,
  siAlPrezzoScelto: { valore: 42, intervallo: { min: 36, max: 48 } } satisfies Percentuale,
  perEta: [
    { etichetta: "30–39 anni", prezzo: 13 },
    { etichetta: "40–59 anni", prezzo: 15 },
  ],
};

// Step 4 · Lo compreresti?

export const affidabilitaSimulazione: Affidabilita = { livello: "media", punteggio: 6 };

export const risposte = {
  prezzo: 14,
  si: { valore: 42, intervallo: { min: 36, max: 48 } } satisfies Percentuale,
  forse: { valore: 31, intervallo: { min: 25, max: 37 } } satisfies Percentuale,
  no: { valore: 27, intervallo: { min: 21, max: 33 } } satisfies Percentuale,
  commenti: [
    {
      risposta: "Sì",
      profilo: "Donna, 36 anni, Nord",
      testo:
        "Il tubetto in alluminio mi piace, la terrei in borsa. A questo prezzo la comprerei.",
    },
    {
      risposta: "Forse",
      profilo: "Donna, 52 anni, Centro",
      testo:
        "Il profumo di fico mi incuriosisce, ma 14 € per una crema mani sono tanti. La proverei in offerta.",
    },
    {
      risposta: "No",
      profilo: "Uomo, 45 anni, Sud",
      testo: "Uso già una crema della farmacia che costa la metà.",
    },
  ],
};

// Step 5 · Quanto ci guadagni?

export const costi = {
  prezzo: 14,
  costoPerPezzo: 3.5,
  costoPerPezzoIntervallo: { min: 3, max: 4 },
  commissioniPercento: 5,
  costiDiLancio: 4000,
};

export const margini = {
  perPezzo: 9.8,
  perPezzoIntervallo: { min: 9.3, max: 10.3 },
  percentualeDelPrezzo: 70,
  pareggio: 409,
  pareggioIntervallo: { min: 389, max: 431 },
  guadagnoAMillePezzi: 5800,
};

/** Guadagno totale = margine per pezzo × pezzi − costi di lancio. */
export const serieGuadagno: readonly SerieGrafico[] = [
  {
    id: "prezzo-12",
    etichetta: "A 12 €",
    colore: "grigio",
    tratteggiata: true,
    punti: [
      { x: 0, valore: -4000 },
      { x: 250, valore: -2025 },
      { x: 500, valore: -50 },
      { x: 750, valore: 1925 },
      { x: 1000, valore: 3900 },
      { x: 1250, valore: 5875 },
      { x: 1500, valore: 7850 },
    ],
  },
  {
    id: "prezzo-14",
    etichetta: "A 14 € (scelto)",
    colore: "blu",
    // Banda: costo per pezzo tra 3 e 4 €, cioè margine tra 9,30 e 10,30 €.
    punti: [
      { x: 0, valore: -4000, banda: [-4000, -4000] },
      { x: 250, valore: -1550, banda: [-1675, -1425] },
      { x: 500, valore: 900, banda: [650, 1150] },
      { x: 750, valore: 3350, banda: [2975, 3725] },
      { x: 1000, valore: 5800, banda: [5300, 6300] },
      { x: 1250, valore: 8250, banda: [7625, 8875] },
      { x: 1500, valore: 10700, banda: [9950, 11450] },
    ],
  },
  {
    id: "prezzo-16",
    etichetta: "A 16 €",
    colore: "arancio",
    tratteggiata: true,
    punti: [
      { x: 0, valore: -4000 },
      { x: 250, valore: -1075 },
      { x: 500, valore: 1850 },
      { x: 750, valore: 4775 },
      { x: 1000, valore: 7700 },
      { x: 1250, valore: 10625 },
      { x: 1500, valore: 13550 },
    ],
  },
];

// Step 7 · Rivedi e decidi

export type Verdetto = "lancia" | "modifica" | "fermati";

export const verdetto: { scelta: Verdetto; motivo: string } = {
  scelta: "modifica",
  motivo:
    "Il prodotto piace: a 14 € il 42% dei clienti simulati lo comprerebbe. Molti dei no però parlano del prezzo, e a 12 € i sì salgono al 51%. Prima di produrre, prova lo scenario B con persone vere.",
};

export interface Scenario {
  id: string;
  nome: string;
  descrizione: string;
  prezzo: number;
  si: Percentuale;
  affidabilita: Affidabilita;
  pareggio: number;
  attuale: boolean;
}

export const scenari: readonly Scenario[] = [
  {
    id: "a",
    nome: "Scenario A",
    descrizione: "Tubetto da 75 ml, 30–59 anni",
    prezzo: 14,
    si: { valore: 42, intervallo: { min: 36, max: 48 } },
    affidabilita: { livello: "media", punteggio: 6 },
    pareggio: 409,
    attuale: true,
  },
  {
    id: "b",
    nome: "Scenario B",
    descrizione: "Tubetto da 75 ml, 30–59 anni",
    prezzo: 12,
    si: { valore: 51, intervallo: { min: 45, max: 57 } },
    affidabilita: { livello: "media", punteggio: 6 },
    pareggio: 507,
    attuale: false,
  },
  {
    id: "c",
    nome: "Scenario C",
    descrizione: "Tubetto da 75 ml, solo 40–59 anni",
    prezzo: 16,
    si: { valore: 35, intervallo: { min: 28, max: 42 } },
    affidabilita: { livello: "bassa", punteggio: 3 },
    pareggio: 342,
    attuale: false,
  },
];
