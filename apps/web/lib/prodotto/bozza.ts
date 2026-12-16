/**
 * La bozza della scheda prodotto, salvata nel browser (localStorage) a ogni modifica.
 * L'API accetta solo schede complete: finché la scheda non è valida, la bozza
 * resta qui, così ricaricare la pagina non fa perdere quello che è stato scritto.
 */

import { VALORI_VUOTI, type ValoriScheda } from "./scheda";

/** Il test non esiste ancora: la bozza della pagina /test/nuovo. */
export const BOZZA_NUOVO_TEST = "nuovo";

export function chiaveBozza(testId: string): string {
  return `campione:bozza-prodotto:${testId}`;
}

/** Trasforma il testo salvato in valori del form; null se manca o è rovinato. */
export function leggiBozza(salvata: string | null): ValoriScheda | null {
  if (salvata === null) return null;
  let dati: unknown;
  try {
    dati = JSON.parse(salvata);
  } catch {
    return null;
  }
  if (typeof dati !== "object" || dati === null) return null;

  const valori: ValoriScheda = { ...VALORI_VUOTI };
  for (const campo of Object.keys(VALORI_VUOTI) as (keyof ValoriScheda)[]) {
    const valore: unknown = (dati as Record<string, unknown>)[campo];
    if (typeof valore !== "string") return null;
    if (campo === "categoria") {
      if (!["", "food", "beauty", "altro"].includes(valore)) return null;
      valori.categoria = valore as ValoriScheda["categoria"];
    } else {
      valori[campo] = valore;
    }
  }
  return valori;
}

export function scriviBozza(valori: ValoriScheda): string {
  return JSON.stringify(valori);
}

export function stessiValori(a: ValoriScheda, b: ValoriScheda): boolean {
  return (Object.keys(VALORI_VUOTI) as (keyof ValoriScheda)[]).every((c) => a[c] === b[c]);
}
