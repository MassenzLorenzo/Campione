/**
 * Dati per GraficoConBanda: ogni serie ha una linea e, se serve, una banda
 * d'errore (minimo e massimo per ogni punto).
 */

import { formatta, formattaIntervallo, type FormatoNumero } from "./formato";

export type ColoreSerie = "blu" | "arancio" | "verde" | "grigio";

export interface PuntoConBanda {
  x: number;
  valore: number;
  /** Margine d'errore del punto: [minimo, massimo]. */
  banda?: readonly [number, number];
}

export interface SerieGrafico {
  id: string;
  etichetta: string;
  colore: ColoreSerie;
  /** Linea tratteggiata: per le serie di confronto. */
  tratteggiata?: boolean;
  punti: readonly PuntoConBanda[];
}

export type ValoreRiga = number | readonly [number, number];

/** Una riga per ogni x, come la vuole Recharts. */
export type RigaGrafico = { x: number } & Record<string, ValoreRiga>;

export function chiaveBanda(idSerie: string): string {
  return `${idSerie}__banda`;
}

export function serieConBanda(serie: SerieGrafico): boolean {
  return serie.punti.some((p) => p.banda !== undefined);
}

function controllaPunto(serie: SerieGrafico, punto: PuntoConBanda): void {
  if (!punto.banda) return;
  const [min, max] = punto.banda;
  if (min > punto.valore || punto.valore > max) {
    throw new Error(
      `Serie "${serie.id}", x=${punto.x}: il valore deve stare dentro la banda`,
    );
  }
}

/**
 * Unisce più serie in righe ordinate per x. Le serie possono avere x diversi:
 * in una riga compaiono solo le serie che hanno un punto in quella x.
 */
export function unisciSerie(serie: readonly SerieGrafico[]): RigaGrafico[] {
  const righe = new Map<number, RigaGrafico>();
  const id = new Set<string>();

  for (const s of serie) {
    if (id.has(s.id)) {
      throw new Error(`Due serie hanno lo stesso id "${s.id}"`);
    }
    id.add(s.id);

    for (const punto of s.punti) {
      controllaPunto(s, punto);
      const riga = righe.get(punto.x) ?? { x: punto.x };
      riga[s.id] = punto.valore;
      if (punto.banda) {
        riga[chiaveBanda(s.id)] = punto.banda;
      }
      righe.set(punto.x, riga);
    }
  }

  return [...righe.values()].sort((a, b) => a.x - b.x);
}

function eBanda(valore: unknown): valore is readonly [number, number] {
  return (
    Array.isArray(valore) &&
    valore.length === 2 &&
    typeof valore[0] === "number" &&
    typeof valore[1] === "number"
  );
}

/** Testo del tooltip: un valore ("42%") o una banda ("tra 36% e 48%"). */
export function descriviValore(valore: unknown, formato: FormatoNumero): string {
  if (typeof valore === "number") return formatta(valore, formato);
  if (eBanda(valore)) {
    return formattaIntervallo({ min: valore[0], max: valore[1] }, formato);
  }
  return "";
}
