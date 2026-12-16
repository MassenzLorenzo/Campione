"use server";

import { redirect } from "next/navigation";
import { MESSAGGIO_SCHEDA_NON_VALIDA, modificaProdotto } from "@/lib/api/prodotto";
import { aggiornaStep } from "@/lib/api/test";
import { indirizzoStep, stepVicini } from "@/lib/navigazione";
import type { NumeroStep } from "@/lib/percorso";
import { verificaProdotto, type EsitoSalvataggio } from "@/lib/prodotto/scheda";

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

/** Step 1: salva la scheda prodotto. La chiama il salvataggio automatico del form. */
export async function salvaProdotto(testId: string, dati: unknown): Promise<EsitoSalvataggio> {
  const prodotto = verificaProdotto(dati);
  if (prodotto === null) return { salvato: false, messaggio: MESSAGGIO_SCHEDA_NON_VALIDA };

  const esito = await modificaProdotto(testId, prodotto);
  if (esito.esito === "ok") return { salvato: true };
  if (esito.esito === "non-trovato") {
    return { salvato: false, messaggio: "Questo test non esiste più." };
  }
  return { salvato: false, messaggio: esito.messaggio };
}

/** Step 1, "Avanti": salva la scheda e apre lo step 2. Se qualcosa va storto non si muove. */
export async function salvaProdottoEAvanza(
  testId: string,
  dati: unknown,
): Promise<EsitoSalvataggio> {
  const esito = await salvaProdotto(testId, dati);
  if (!esito.salvato) return esito;
  await vaiAvanti(testId, 1);
  return esito;
}
