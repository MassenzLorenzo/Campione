/**
 * Chiamate all'API per la scheda prodotto dello step 1 (S1-02). Si usano solo dal server Next.js.
 * Non lanciano mai: ogni problema diventa un esito con un messaggio in italiano.
 */

import { apiUrl } from "@/lib/api/indirizzo";
import { chiamaApi, indirizzoApiTest, corpoJson, type Esito } from "@/lib/api/richiesta";
import type { Prodotto, ProdottoInput, Test } from "@/lib/api/tipi";

export const MESSAGGIO_SCHEDA_NON_VALIDA =
  "Il server non ha accettato la scheda: controlla i campi e riprova.";

/** Una scheda rifiutata dal server (422) va spiegata, non trattata come risposta strana. */
const MESSAGGI = { 422: MESSAGGIO_SCHEDA_NON_VALIDA };

/**
 * La forma è garantita dal contratto API: controllare l'id basta a scoprire un server sbagliato.
 */
function conId<T extends { id: string }>(body: unknown): body is T {
  return typeof body === "object" && body !== null && "id" in body && typeof body.id === "string";
}

/** POST /test: crea un test nuovo con la sua scheda prodotto. */
export function creaTest(prodotto: ProdottoInput): Promise<Esito<Test>> {
  return chiamaApi(`${apiUrl()}/test`, conId<Test>, corpoJson(prodotto, "POST"), MESSAGGI);
}

/** PUT /test/{id}/prodotto: sostituisce la scheda prodotto di un test. */
export function modificaProdotto(testId: string, prodotto: ProdottoInput): Promise<Esito<Prodotto>> {
  return chiamaApi(
    indirizzoApiTest(testId, "/prodotto"),
    conId<Prodotto>,
    corpoJson(prodotto),
    MESSAGGI,
  );
}
