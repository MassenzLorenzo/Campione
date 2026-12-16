/**
 * Chiamate all'API per il test e il suo step (APP-02). Si usano solo dal server Next.js.
 * Non lanciano mai: ogni problema diventa un esito con un messaggio in italiano.
 */

import { apiUrl } from "@/lib/api/indirizzo";
import type { StepInput, Test } from "@/lib/api/tipi";
import type { NumeroStep } from "@/lib/percorso";

const TIMEOUT_MS = 5000;

export type EsitoTest =
  | { esito: "ok"; test: Test }
  | { esito: "non-trovato" }
  | { esito: "errore"; messaggio: string };

export const MESSAGGIO_NON_RAGGIUNGIBILE =
  "Non riusciamo a contattare il server di Campione. Riprova tra poco.";
export const MESSAGGIO_RISPOSTA_STRANA =
  "Il server ha risposto in un modo che non ci aspettavamo. Riprova tra poco.";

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

function indirizzo(testId: string, parte = ""): string {
  return `${apiUrl()}/test/${encodeURIComponent(testId)}${parte}`;
}

async function esitoDaRisposta(risposta: Response): Promise<EsitoTest> {
  if (risposta.status === 404) return { esito: "non-trovato" };
  if (!risposta.ok) return { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
  const body: unknown = await risposta.json();
  return eTest(body)
    ? { esito: "ok", test: body }
    : { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
}

async function chiama(url: string, init: RequestInit = {}): Promise<EsitoTest> {
  try {
    const risposta = await fetch(url, {
      ...init,
      cache: "no-store",
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
    return await esitoDaRisposta(risposta);
  } catch {
    return { esito: "errore", messaggio: MESSAGGIO_NON_RAGGIUNGIBILE };
  }
}

/** GET /test/{id}: il test con lo step più avanzato raggiunto. */
export function leggiTest(testId: string): Promise<EsitoTest> {
  return chiama(indirizzo(testId));
}

/**
 * PUT /test/{id}/step: salva lo step raggiunto con Avanti. L'API tiene il più avanzato
 * tra quello salvato e questo, e risponde 409 se si prova a saltare uno step.
 */
export function aggiornaStep(testId: string, step: NumeroStep): Promise<EsitoTest> {
  const corpo: StepInput = { step };
  return chiama(indirizzo(testId, "/step"), {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(corpo),
  });
}
