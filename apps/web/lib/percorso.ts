/**
 * Il percorso di un test: 8 step divisi in 4 fasi (docs/flusso-utente.md).
 */

export type Fase = "prepara" | "simula" | "verifica" | "decidi";

export type NumeroStep = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;

export interface Step {
  numero: NumeroStep;
  titolo: string;
  fase: Fase;
  /** Nel prototipo lo step si fa a mano (import CSV o inserimento manuale). */
  manuale: boolean;
}

export interface InfoFase {
  id: Fase;
  nome: string;
}

export const FASI: readonly InfoFase[] = [
  { id: "prepara", nome: "Prepara" },
  { id: "simula", nome: "Simula" },
  { id: "verifica", nome: "Verifica" },
  { id: "decidi", nome: "Decidi" },
];

export const STEP: readonly Step[] = [
  { numero: 1, titolo: "Descrivi il prodotto", fase: "prepara", manuale: false },
  { numero: 2, titolo: "Scegli il target", fase: "prepara", manuale: false },
  { numero: 3, titolo: "Trova il prezzo", fase: "simula", manuale: false },
  { numero: 4, titolo: "Lo compreresti?", fase: "simula", manuale: false },
  { numero: 5, titolo: "Quanto ci guadagni?", fase: "simula", manuale: false },
  { numero: 6, titolo: "Persone vere", fase: "verifica", manuale: true },
  { numero: 7, titolo: "Rivedi e decidi", fase: "decidi", manuale: false },
  { numero: 8, titolo: "Dopo il lancio", fase: "decidi", manuale: true },
];

export const TOTALE_STEP = STEP.length;

export function trovaStep(numero: NumeroStep): Step {
  const step = STEP.find((s) => s.numero === numero);
  if (!step) {
    throw new Error(`Step ${numero} non esiste`);
  }
  return step;
}

export function stepDellaFase(fase: Fase): Step[] {
  return STEP.filter((s) => s.fase === fase);
}

export function nomeFase(fase: Fase): string {
  const info = FASI.find((f) => f.id === fase);
  if (!info) {
    throw new Error(`Fase ${fase} non esiste`);
  }
  return info.nome;
}

/** "01 / 08": il contatore mostrato sopra il titolo di ogni step. */
export function contatoreStep(numero: NumeroStep): string {
  const due = (n: number) => String(n).padStart(2, "0");
  return `${due(numero)} / ${due(TOTALE_STEP)}`;
}
