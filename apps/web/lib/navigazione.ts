/**
 * Navigazione tra gli step di un test vero (APP-02).
 *
 * Il test salva sull'API lo step più avanzato raggiunto (`step_corrente`); lo step che
 * l'utente sta guardando è nell'indirizzo /test/[id]/step/[n]. Così tornare indietro
 * non fa perdere gli step già fatti e ricaricare la pagina lascia l'utente dov'era.
 */

import { STEP, TOTALE_STEP, type NumeroStep } from "@/lib/percorso";

export function eNumeroStep(numero: number): numero is NumeroStep {
  return Number.isInteger(numero) && numero >= 1 && numero <= TOTALE_STEP;
}

/** Legge il parametro [n] della rotta: solo una cifra da 1 a 8. */
export function leggiNumeroStep(parametro: string): NumeroStep | null {
  if (!/^\d$/.test(parametro)) return null;
  const numero = Number(parametro);
  return eNumeroStep(numero) ? numero : null;
}

/** Lo step salvato sull'API, ricondotto a uno step valido. */
export function stepRaggiunto(stepCorrente: number): NumeroStep {
  const numero = Math.min(Math.max(Math.trunc(stepCorrente), 1), TOTALE_STEP);
  return eNumeroStep(numero) ? numero : 1;
}

export function indirizzoTest(testId: string): string {
  return `/test/${encodeURIComponent(testId)}`;
}

export function indirizzoStep(testId: string, numero: NumeroStep): string {
  return `${indirizzoTest(testId)}/step/${numero}`;
}

/** Si può aprire uno step già raggiunto, mai uno più avanti. */
export function stepApribile(numero: NumeroStep, raggiunto: NumeroStep): boolean {
  return numero <= raggiunto;
}

/** Gli step già fatti: tutti quelli prima dello step più avanzato raggiunto. */
export function stepFatti(raggiunto: NumeroStep): NumeroStep[] {
  return STEP.map((s) => s.numero).filter((n) => n < raggiunto);
}

/** Gli indirizzi da passare allo Stepper: solo gli step già raggiunti. */
export function linkStep(
  testId: string,
  raggiunto: NumeroStep,
): Partial<Record<NumeroStep, string>> {
  return Object.fromEntries(
    STEP.filter((s) => stepApribile(s.numero, raggiunto)).map((s) => [
      s.numero,
      indirizzoStep(testId, s.numero),
    ]),
  );
}

export function stepVicini(numero: NumeroStep): {
  precedente: NumeroStep | null;
  successivo: NumeroStep | null;
} {
  const precedente = numero - 1;
  const successivo = numero + 1;
  return {
    precedente: eNumeroStep(precedente) ? precedente : null,
    successivo: eNumeroStep(successivo) ? successivo : null,
  };
}

/** Descrizione breve sotto il titolo di ogni step. */
export const DESCRIZIONE_STEP: Record<NumeroStep, string> = {
  1: "Descrivi il prodotto che vuoi testare: nome, categoria, confezione e prezzo indicativo.",
  2: "Scegli le persone a cui vuoi vendere. Campione prepara i clienti simulati con queste caratteristiche.",
  3: "I clienti simulati vedono il prodotto a prezzi diversi: trovi la fascia di prezzo che convince di più.",
  4: "I clienti simulati rispondono sì, forse o no e spiegano perché. Ogni percentuale ha il suo margine d'errore.",
  5: "Inserisci i costi e guarda quanto guadagni a ogni pezzo e quanti pezzi devi vendere per rientrare.",
  6: "Confronta i clienti simulati con le risposte di persone vere. Nel prototipo si importa un file CSV a mano.",
  7: "Rivedi i risultati, cambia prezzo, target o confezione e confronta gli scenari prima di decidere.",
  8: "Dopo il lancio inserisci le vendite vere e confrontale con la stima. Nel prototipo si fa a mano.",
};

/** La issue che porterà la schermata vera di ogni step. */
export const SCHERMATA_IN_ARRIVO: Record<NumeroStep, string> = {
  1: "S1-02 (#14)",
  2: "S2-02 (#16)",
  3: "S3-02 (#23)",
  4: "S4-02 (#20)",
  5: "S5-02 (#26)",
  6: "S6-01 (#31)",
  7: "S7-03 (#30)",
  8: "S8-01 (#33)",
};
