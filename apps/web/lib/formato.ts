/**
 * Formati dei numeri mostrati all'utente, in italiano.
 */

export interface Intervallo {
  min: number;
  max: number;
}

export type FormatoNumero = "euro" | "percentuale" | "pezzi" | "numero";

// In italiano Intl non separa le migliaia sotto 10.000 ("1500"): lo forziamo,
// così "4.000 €" e "10.700 €" si leggono allo stesso modo.
const euroInteri = new Intl.NumberFormat("it-IT", {
  style: "currency",
  currency: "EUR",
  maximumFractionDigits: 0,
  useGrouping: "always",
});

const euroConCentesimi = new Intl.NumberFormat("it-IT", {
  style: "currency",
  currency: "EUR",
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
  useGrouping: "always",
});

const numeroIntero = new Intl.NumberFormat("it-IT", {
  maximumFractionDigits: 0,
  useGrouping: "always",
});

/** 14 → "14 €", 9.8 → "9,80 €": i centesimi compaiono solo se servono. */
export function formattaEuro(valore: number): string {
  const formato = Number.isInteger(valore) ? euroInteri : euroConCentesimi;
  return formato.format(valore);
}

/** Percentuale già espressa da 0 a 100: 42 → "42%". */
export function formattaPercentuale(valore: number): string {
  return `${Math.round(valore)}%`;
}

export function formattaNumero(valore: number): string {
  return numeroIntero.format(valore);
}

export function formattaPezzi(valore: number): string {
  return `${formattaNumero(valore)} pezzi`;
}

export function formatta(valore: number, formato: FormatoNumero): string {
  switch (formato) {
    case "euro":
      return formattaEuro(valore);
    case "percentuale":
      return formattaPercentuale(valore);
    case "pezzi":
      return formattaPezzi(valore);
    case "numero":
      return formattaNumero(valore);
  }
}

/** { min: 36, max: 48 } → "tra 36% e 48%". */
export function formattaIntervallo(
  intervallo: Intervallo,
  formato: FormatoNumero,
): string {
  if (intervallo.min > intervallo.max) {
    throw new Error("Intervallo non valido: il minimo supera il massimo");
  }
  return `tra ${formatta(intervallo.min, formato)} e ${formatta(intervallo.max, formato)}`;
}
