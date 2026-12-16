/**
 * Chiamate all'API per la scheda prodotto dello step 1 (S1-02). Si usano solo dal server Next.js.
 * Non lanciano mai: ogni problema diventa un esito con un messaggio in italiano.
 */

import { apiUrl } from "@/lib/api/indirizzo";
import {
  type Esito,
  indirizzoApiTest,
  MESSAGGIO_NON_RAGGIUNGIBILE,
  MESSAGGIO_RISPOSTA_STRANA,
} from "@/lib/api/richiesta";
import type { Prodotto, ProdottoInput, Test } from "@/lib/api/tipi";

const TIMEOUT_MS = 5000;

export const MESSAGGIO_SCHEDA_NON_VALIDA =
  "Il server non ha accettato la scheda: controlla i campi e riprova.";

function eOggettoConId(body: unknown): body is { id: string } {
  return typeof body === "object" && body !== null && "id" in body && typeof body.id === "string";
}

/**
 * Come chiamaApi di richiesta.ts, ma con un messaggio dedicato al 422:
 * una scheda rifiutata dal server va spiegata, non trattata come risposta strana.
 */
async function chiama<T>(url: string, metodo: "POST" | "PUT", corpo: ProdottoInput): Promise<Esito<T>> {
  let risposta: Response;
  try {
    risposta = await fetch(url, {
      method: metodo,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(corpo),
      cache: "no-store",
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch {
    return { esito: "errore", messaggio: MESSAGGIO_NON_RAGGIUNGIBILE };
  }
  if (risposta.status === 404) return { esito: "non-trovato" };
  if (risposta.status === 422) return { esito: "errore", messaggio: MESSAGGIO_SCHEDA_NON_VALIDA };
  if (!risposta.ok) return { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };

  let body: unknown;
  try {
    body = await risposta.json();
  } catch {
    return { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
  }
  // La forma è garantita dal contratto API: controllare l'id basta a scoprire un server sbagliato.
  return eOggettoConId(body)
    ? { esito: "ok", dati: body as T }
    : { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
}

/** POST /test: crea un test nuovo con la sua scheda prodotto. */
export function creaTest(prodotto: ProdottoInput): Promise<Esito<Test>> {
  return chiama<Test>(`${apiUrl()}/test`, "POST", prodotto);
}

/** PUT /test/{id}/prodotto: sostituisce la scheda prodotto di un test. */
export function modificaProdotto(testId: string, prodotto: ProdottoInput): Promise<Esito<Prodotto>> {
  return chiama<Prodotto>(indirizzoApiTest(testId, "/prodotto"), "PUT", prodotto);
}
