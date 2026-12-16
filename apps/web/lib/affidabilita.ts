/**
 * Indice di affidabilità di una stima. I livelli sono quelli di MOT-04:
 * la regola che li calcola sta nel motore, qui c'è solo come mostrarli.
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

const SPIEGAZIONI: Record<LivelloAffidabilita, string> = {
  alta: "Ripetendo la simulazione il risultato cambia poco.",
  media:
    "Ripetendo la simulazione il risultato cambia di qualche punto: prendilo come un'indicazione.",
  bassa:
    "Il risultato cambia molto da una ripetizione all'altra: non usarlo da solo per decidere.",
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
