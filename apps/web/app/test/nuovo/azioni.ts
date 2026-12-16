"use server";

import { redirect } from "next/navigation";
import { MESSAGGIO_SCHEDA_NON_VALIDA, creaTest } from "@/lib/api/prodotto";
import { aggiornaStep } from "@/lib/api/test";
import { indirizzoStep } from "@/lib/navigazione";
import { verificaProdotto, type EsitoSalvataggio } from "@/lib/prodotto/scheda";

/**
 * Crea il test con la scheda dello step 1 e apre lo step 2.
 * Se il passaggio allo step 2 non si salva, il test esiste già: si apre il suo step 1.
 */
export async function creaTestEAvanza(dati: unknown): Promise<EsitoSalvataggio> {
  const prodotto = verificaProdotto(dati);
  if (prodotto === null) return { salvato: false, messaggio: MESSAGGIO_SCHEDA_NON_VALIDA };

  const creato = await creaTest(prodotto);
  if (creato.esito !== "ok") {
    return {
      salvato: false,
      messaggio:
        creato.esito === "errore" ? creato.messaggio : "Non siamo riusciti a creare il test.",
    };
  }

  const testId = creato.dati.id;
  const avanzato = await aggiornaStep(testId, 2);
  if (avanzato.esito !== "ok") redirect(`${indirizzoStep(testId, 1)}?errore=salvataggio`);
  redirect(indirizzoStep(testId, 2));
}
