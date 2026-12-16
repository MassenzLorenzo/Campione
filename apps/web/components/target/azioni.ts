"use server";

import { aggiornaTarget, type EsitoTarget } from "@/lib/api/target";
import type { TargetInput } from "@/lib/api/tipi";
import { sceltaDelTarget } from "@/lib/target";

/** Salva il target dello step 2 e restituisce il nuovo riepilogo dei clienti simulati. */
export async function salvaTarget(testId: string, scelta: TargetInput): Promise<EsitoTarget> {
  return aggiornaTarget(testId, sceltaDelTarget(scelta));
}
