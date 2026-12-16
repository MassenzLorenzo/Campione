/**
 * Step 2 "Scegli il target" (scheda B2): le opzioni dei selettori e i calcoli del
 * riepilogo. I valori sono quelli del panel Istat dell'API (S2-01): una lista vuota
 * vuol dire "tutti", quindi il target vuoto è la popolazione italiana di 18–79 anni.
 */

import type { Conteggio, Target, TargetInput } from "@/lib/api/tipi";
import { formattaNumero } from "@/lib/formato";

export type FasciaEta = TargetInput["fasce_eta"][number];
export type Sesso = TargetInput["sessi"][number];
export type Ripartizione = TargetInput["ripartizioni"][number];

export interface Opzione<V> {
  valore: V;
  etichetta: string;
}

export interface GruppoOpzioni<V> {
  criterio: keyof TargetInput;
  titolo: string;
  aiuto?: string;
  opzioni: readonly Opzione<V>[];
}

export const GRUPPO_ETA = {
  criterio: "fasce_eta",
  titolo: "Età",
  opzioni: [
    { valore: "18-24", etichetta: "18–24" },
    { valore: "25-34", etichetta: "25–34" },
    { valore: "35-44", etichetta: "35–44" },
    { valore: "45-54", etichetta: "45–54" },
    { valore: "55-64", etichetta: "55–64" },
    { valore: "65-74", etichetta: "65–74" },
    { valore: "75-79", etichetta: "75–79" },
  ],
} as const satisfies GruppoOpzioni<FasciaEta>;

export const GRUPPO_SESSO = {
  criterio: "sessi",
  titolo: "Sesso",
  opzioni: [
    { valore: "F", etichetta: "Donne" },
    { valore: "M", etichetta: "Uomini" },
  ],
} as const satisfies GruppoOpzioni<Sesso>;

export const GRUPPO_AREA = {
  criterio: "ripartizioni",
  titolo: "Zona",
  opzioni: [
    { valore: "nord-ovest", etichetta: "Nord-ovest" },
    { valore: "nord-est", etichetta: "Nord-est" },
    { valore: "centro", etichetta: "Centro" },
    { valore: "sud", etichetta: "Sud" },
    { valore: "isole", etichetta: "Isole" },
  ],
} as const satisfies GruppoOpzioni<Ripartizione>;

export const GRUPPO_REDDITO = {
  criterio: "quinti_reddito",
  titolo: "Reddito della famiglia",
  aiuto: "Ogni fascia è un quinto delle famiglie italiane, dal reddito più basso al più alto.",
  opzioni: [
    { valore: 1, etichetta: "Più basso" },
    { valore: 2, etichetta: "Medio-basso" },
    { valore: 3, etichetta: "Medio" },
    { valore: 4, etichetta: "Medio-alto" },
    { valore: 5, etichetta: "Più alto" },
  ],
} as const satisfies GruppoOpzioni<number>;

/** Il target predefinito: nessun filtro, cioè tutti gli italiani di 18–79 anni. */
export const TARGET_ITALIA: TargetInput = {
  fasce_eta: [],
  sessi: [],
  ripartizioni: [],
  quinti_reddito: [],
};

/**
 * Sotto questa soglia i risultati di un gruppo hanno sempre affidabilità bassa
 * (ADR 0006, PROFILI_MEDIA in apps/api/motore/affidabilita.py).
 */
export const PROFILI_MINIMI_GRUPPO = 30;

/** Solo le scelte del target, senza il riepilogo che l'API aggiunge. */
export function sceltaDelTarget(target: TargetInput): TargetInput {
  return {
    fasce_eta: [...target.fasce_eta],
    sessi: [...target.sessi],
    ripartizioni: [...target.ripartizioni],
    quinti_reddito: [...target.quinti_reddito],
  };
}

/**
 * Aggiunge o toglie un'opzione, tenendo l'ordine dei selettori. Se alla fine ci sono
 * tutte le opzioni, il criterio torna vuoto: "tutti" si scrive in un solo modo.
 */
export function cambiaOpzione<V>(scelte: readonly V[], valore: V, tutte: readonly V[]): V[] {
  const nuove = scelte.includes(valore)
    ? scelte.filter((s) => s !== valore)
    : tutte.filter((t) => t === valore || scelte.includes(t));
  return nuove.length === tutte.length ? [] : nuove;
}

export function eTuttaItalia(target: TargetInput): boolean {
  return (
    target.fasce_eta.length === 0 &&
    target.sessi.length === 0 &&
    target.ripartizioni.length === 0 &&
    target.quinti_reddito.length === 0
  );
}

/** I gruppi con qualche profilo ma meno della soglia: lì l'affidabilità sarà bassa. */
export function gruppiConPochiProfili(target: Target): Conteggio[] {
  return [...target.per_eta, ...target.per_area].filter(
    (g) => g.profili > 0 && g.profili < PROFILI_MINIMI_GRUPPO,
  );
}

/** Larghezza della barra di un gruppo, in percentuale del gruppo più numeroso. */
export function larghezzaBarra(profili: number, gruppi: readonly Conteggio[]): number {
  const massimo = Math.max(0, ...gruppi.map((g) => g.profili));
  return massimo === 0 ? 0 : (profili / massimo) * 100;
}

const unDecimale = new Intl.NumberFormat("it-IT", { maximumFractionDigits: 1 });

/** 15916412 → "15,9 milioni di persone"; sotto il milione 120000 → "120.000 persone". */
export function personeInParole(persone: number): string {
  if (persone >= 1_000_000) {
    const milioni = unDecimale.format(persone / 1_000_000);
    return `${milioni} ${milioni === "1" ? "milione" : "milioni"} di persone`;
  }
  return `${formattaNumero(persone)} persone`;
}

/** Sotto questa quota il numero con un decimale diventerebbe "0%". */
const QUOTA_MINIMA_MOSTRATA = 0.05;

/** 34.9 → "34,9%"; una quota che con un decimale sarebbe "0%" → "meno dello 0,1%". */
export function quotaInParole(quota: number): string {
  if (quota < QUOTA_MINIMA_MOSTRATA) return "meno dello 0,1%";
  return `${unDecimale.format(quota)}%`;
}
