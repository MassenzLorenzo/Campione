/**
 * Indice di affidabilità di una stima. La regola che lo calcola sta nel motore
 * (apps/api/motore/affidabilita.py, ADR 0006): qui c'è solo come mostrarlo.
 */

export type LivelloAffidabilita = "alta" | "media" | "bassa";

export interface Affidabilita {
  livello: LivelloAffidabilita;
  /** Punteggio da 0 a 10, se il motore lo fornisce. */
  punteggio?: number;
}

export const TACCHE_TOTALI = 10;

const NOMI: Record<LivelloAffidabilita, string> = {
  alta: "alta",
  media: "media",
  bassa: "bassa",
};

/** Cosa misura l'indice, da mostrare vicino ai risultati (ADR 0006). */
export const SIGNIFICATO_AFFIDABILITA =
  "L'affidabilità dice quanto il risultato resta uguale ripetendo la simulazione e con clienti simulati diversi. Non dice quanto è vicino a quello che farebbero le persone vere: i clienti simulati sono più ottimisti.";

const SPIEGAZIONI: Record<LivelloAffidabilita, string> = {
  alta: "Ripetendo la simulazione il risultato cambia di pochi punti e i clienti simulati sono abbastanza.",
  media:
    "Ripetendo la simulazione il risultato cambia di qualche punto, o i clienti simulati sono pochi: prendilo come un'indicazione.",
  bassa:
    "Il risultato cambia molto da una ripetizione all'altra, o i clienti simulati sono troppo pochi: non usarlo da solo per decidere.",
};

export function nomeLivello(livello: LivelloAffidabilita): string {
  return NOMI[livello];
}

export function spiegazioneLivello(livello: LivelloAffidabilita): string {
  return SPIEGAZIONI[livello];
}

/** Quante tacche colorare: il punteggio arrotondato, tra 0 e 10. */
export function tacchePiene(punteggio: number): number {
  return Math.min(TACCHE_TOTALI, Math.max(0, Math.round(punteggio)));
}
