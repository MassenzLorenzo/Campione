/**
 * Una chiamata all'API dal server Next.js. Non lancia mai: ogni problema diventa
 * un esito con un messaggio in italiano.
 */

import { apiUrl } from "@/lib/api/indirizzo";

const TIMEOUT_MS = 5000;

export type Esito<T> =
  | { esito: "ok"; dati: T }
  | { esito: "non-trovato" }
  | { esito: "errore"; messaggio: string };

export const MESSAGGIO_NON_RAGGIUNGIBILE =
  "Non riusciamo a contattare il server di Campione. Riprova tra poco.";
export const MESSAGGIO_RISPOSTA_STRANA =
  "Il server ha risposto in un modo che non ci aspettavamo. Riprova tra poco.";

/** Indirizzo di una risorsa del test, per esempio /test/{id}/target. */
export function indirizzoApiTest(testId: string, parte = ""): string {
  return `${apiUrl()}/test/${encodeURIComponent(testId)}${parte}`;
}

/** Le opzioni per mandare un corpo JSON con PUT o POST. */
export function corpoJson(corpo: unknown, method: "PUT" | "POST" = "PUT"): RequestInit {
  return {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(corpo),
  };
}

/** Messaggi dedicati a codici di errore precisi, per esempio 422 per dati rifiutati. */
export type MessaggiPerStato = Partial<Record<number, string>>;

async function esitoDaRisposta<T>(
  risposta: Response,
  eValido: (body: unknown) => body is T,
  messaggi: MessaggiPerStato,
): Promise<Esito<T>> {
  if (risposta.status === 404) return { esito: "non-trovato" };
  const messaggio = messaggi[risposta.status];
  if (messaggio !== undefined) return { esito: "errore", messaggio };
  if (!risposta.ok) return { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
  const body: unknown = await risposta.json();
  return eValido(body)
    ? { esito: "ok", dati: body }
    : { esito: "errore", messaggio: MESSAGGIO_RISPOSTA_STRANA };
}

export async function chiamaApi<T>(
  url: string,
  eValido: (body: unknown) => body is T,
  init: RequestInit = {},
  messaggi: MessaggiPerStato = {},
): Promise<Esito<T>> {
  try {
    const risposta = await fetch(url, {
      ...init,
      cache: "no-store",
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
    return await esitoDaRisposta(risposta, eValido, messaggi);
  } catch {
    return { esito: "errore", messaggio: MESSAGGIO_NON_RAGGIUNGIBILE };
  }
}
