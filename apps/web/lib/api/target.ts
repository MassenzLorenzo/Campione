/**
 * Chiamate all'API per il target dello step 2 (S2-01). Si usano solo dal server Next.js.
 * Non lanciano mai: ogni problema diventa un esito con un messaggio in italiano.
 */

import { chiamaApi, indirizzoApiTest, corpoJson, type Esito } from "@/lib/api/richiesta";
import type { Conteggio, Target, TargetInput } from "@/lib/api/tipi";

export type EsitoTarget = Esito<Target>;

function eOggetto(valore: unknown): valore is Record<string, unknown> {
  return typeof valore === "object" && valore !== null;
}

function eConteggi(valore: unknown): valore is Conteggio[] {
  return (
    Array.isArray(valore) &&
    valore.every(
      (c) => eOggetto(c) && typeof c.etichetta === "string" && typeof c.profili === "number",
    )
  );
}

function eTarget(body: unknown): body is Target {
  return (
    eOggetto(body) &&
    typeof body.profili_totali === "number" &&
    typeof body.persone === "number" &&
    typeof body.quota_italiani === "number" &&
    eConteggi(body.per_eta) &&
    eConteggi(body.per_area) &&
    Array.isArray(body.fasce_eta) &&
    Array.isArray(body.sessi) &&
    Array.isArray(body.ripartizioni) &&
    Array.isArray(body.quinti_reddito)
  );
}

/** GET /test/{id}/target: il target salvato, o tutta Italia se non è ancora stato scelto. */
export function leggiTarget(testId: string): Promise<EsitoTarget> {
  return chiamaApi(indirizzoApiTest(testId, "/target"), eTarget);
}

/** PUT /test/{id}/target: salva il target e restituisce come si distribuiscono i profili. */
export function aggiornaTarget(testId: string, scelta: TargetInput): Promise<EsitoTarget> {
  return chiamaApi(indirizzoApiTest(testId, "/target"), eTarget, corpoJson(scelta));
}
