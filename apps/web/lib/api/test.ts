/**
 * Chiamate all'API per il test e il suo step (APP-02). Si usano solo dal server Next.js.
 * Non lanciano mai: ogni problema diventa un esito con un messaggio in italiano.
 */

import { chiamaApi, indirizzoApiTest, corpoJson } from "@/lib/api/richiesta";
import type { StepInput, Test } from "@/lib/api/tipi";
import type { NumeroStep } from "@/lib/percorso";

export { MESSAGGIO_NON_RAGGIUNGIBILE, MESSAGGIO_RISPOSTA_STRANA } from "@/lib/api/richiesta";

export type EsitoTest =
  | { esito: "ok"; test: Test }
  | { esito: "non-trovato" }
  | { esito: "errore"; messaggio: string };

function eTest(body: unknown): body is Test {
  return (
    typeof body === "object" &&
    body !== null &&
    "id" in body &&
    typeof body.id === "string" &&
    "step_corrente" in body &&
    typeof body.step_corrente === "number"
  );
}

async function chiama(url: string, init: RequestInit = {}): Promise<EsitoTest> {
  const esito = await chiamaApi(url, eTest, init);
  return esito.esito === "ok" ? { esito: "ok", test: esito.dati } : esito;
}

/** GET /test/{id}: il test con lo step più avanzato raggiunto. */
export function leggiTest(testId: string): Promise<EsitoTest> {
  return chiama(indirizzoApiTest(testId));
}

/**
 * PUT /test/{id}/step: salva lo step raggiunto con Avanti. L'API tiene il più avanzato
 * tra quello salvato e questo, e risponde 409 se si prova a saltare uno step.
 */
export function aggiornaStep(testId: string, step: NumeroStep): Promise<EsitoTest> {
  const corpo: StepInput = { step };
  return chiama(indirizzoApiTest(testId, "/step"), corpoJson(corpo));
}
