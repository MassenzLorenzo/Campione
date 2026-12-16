"use server";

import { redirect } from "next/navigation";
import { aggiornaStep } from "@/lib/api/test";
import { indirizzoStep, stepVicini } from "@/lib/navigazione";
import type { NumeroStep } from "@/lib/percorso";

/**
 * "Avanti": salva sull'API lo step successivo come raggiunto e lo apre.
 * L'API tiene il più avanzato tra quello salvato e questo, quindi tornare
 * indietro e ripremere Avanti non fa perdere gli step già fatti.
 */
export async function vaiAvanti(testId: string, numero: NumeroStep): Promise<void> {
  const { successivo } = stepVicini(numero);
  if (successivo === null) return;
  const esito = await aggiornaStep(testId, successivo);
  if (esito.esito !== "ok") {
    redirect(`${indirizzoStep(testId, numero)}?errore=salvataggio`);
  }
  redirect(indirizzoStep(testId, successivo));
}
