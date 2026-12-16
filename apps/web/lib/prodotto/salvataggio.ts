/**
 * Stato del salvataggio automatico della scheda prodotto (S1-02).
 * La bozza va sempre nel browser; sull'API va solo una scheda valida e cambiata.
 */

import type { ProdottoInput } from "@/lib/api/tipi";
import { stessoProdotto, verificaScheda, type ValoriScheda } from "./scheda";

/** Attesa dopo l'ultima modifica prima di salvare sull'API. */
export const ATTESA_SALVATAGGIO_MS = 1500;

export type StatoSalvataggio =
  | { tipo: "salvato" }
  | { tipo: "incompleta" }
  | { tipo: "da-salvare"; prodotto: ProdottoInput }
  | { tipo: "in-corso" }
  | { tipo: "errore"; messaggio: string };

/** Cosa fare dopo una modifica del form, rispetto all'ultima scheda salvata sull'API. */
export function statoDopoModifica(
  valori: ValoriScheda,
  ultimoSalvato: ProdottoInput | null,
  immagineUrl: string | null,
): StatoSalvataggio {
  const esito = verificaScheda(valori, immagineUrl);
  if (!esito.valida) return { tipo: "incompleta" };
  if (ultimoSalvato !== null && stessoProdotto(esito.prodotto, ultimoSalvato)) {
    return { tipo: "salvato" };
  }
  return { tipo: "da-salvare", prodotto: esito.prodotto };
}

/** Il testo accanto al form. `nuovoTest`: il test non esiste ancora sull'API. */
export function testoStato(stato: StatoSalvataggio, nuovoTest: boolean): string {
  if (nuovoTest) {
    return "La bozza resta in questo browser. Il test si crea quando premi Avanti.";
  }
  switch (stato.tipo) {
    case "salvato":
      return "Tutte le modifiche sono salvate.";
    case "incompleta":
      return "Bozza salvata in questo browser: completa i campi per salvarla nel test.";
    case "da-salvare":
    case "in-corso":
      return "Salvataggio in corso…";
    case "errore":
      return stato.messaggio;
  }
}
