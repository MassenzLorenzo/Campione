import type { NumeroStep } from "@/lib/percorso";

/** Gli step con una pagina statica nella demo. Il 6 e l'8 nel prototipo sono manuali. */
export const STEP_DEMO = [1, 2, 3, 4, 5, 7] as const satisfies readonly NumeroStep[];

export type StepDemo = (typeof STEP_DEMO)[number];

export function eStepDemo(numero: number): numero is StepDemo {
  return (STEP_DEMO as readonly number[]).includes(numero);
}

/** Legge il parametro della rotta /demo/step/[n]: solo una cifra di uno step demo. */
export function leggiStepDemo(parametro: string): StepDemo | null {
  if (!/^\d$/.test(parametro)) return null;
  const numero = Number(parametro);
  return eStepDemo(numero) ? numero : null;
}

export function indirizzoStepDemo(numero: StepDemo): string {
  return `/demo/step/${numero}`;
}

export function stepDemoVicini(numero: StepDemo): {
  precedente: StepDemo | null;
  successivo: StepDemo | null;
} {
  const indice = STEP_DEMO.indexOf(numero);
  return {
    precedente: STEP_DEMO[indice - 1] ?? null,
    successivo: STEP_DEMO[indice + 1] ?? null,
  };
}

/** Gli step già visti nella demo: lo step 6 resta da fare perché è manuale. */
export function stepDemoFatti(numero: StepDemo): StepDemo[] {
  return STEP_DEMO.filter((n) => n < numero);
}

/** Gli indirizzi da passare allo Stepper: solo gli step che hanno una pagina. */
export function linkStepDemo(): Partial<Record<NumeroStep, string>> {
  return Object.fromEntries(STEP_DEMO.map((n) => [n, indirizzoStepDemo(n)]));
}
