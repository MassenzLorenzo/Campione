/**
 * Step 1 · la scheda del prodotto (S1-02): valori del form, validazione con gli
 * stessi limiti dell'API (apps/api/schemas/prodotto.py) e conversione per l'API.
 * Lo stesso schema valida il form nel browser e i dati nelle server action.
 */

import { z } from "zod";
import type { Prodotto, ProdottoInput } from "@/lib/api/tipi";

export type Categoria = ProdottoInput["categoria"];

export const CATEGORIE: readonly { valore: Categoria; etichetta: string }[] = [
  { valore: "food", etichetta: "Alimentari" },
  { valore: "beauty", etichetta: "Cosmetica" },
  { valore: "altro", etichetta: "Altro" },
];

/** I valori come li scrive l'utente: il prezzo resta testo ("14,90") finché non è valido. */
export interface ValoriScheda {
  nome: string;
  categoria: Categoria | "";
  descrizione: string;
  confezione: string;
  prezzo: string;
  canale_vendita: string;
}

export type CampoScheda = keyof ValoriScheda;

export type ErroriScheda = Partial<Record<CampoScheda, string>>;

export type EsitoScheda =
  | { valida: true; prodotto: ProdottoInput }
  | { valida: false; errori: ErroriScheda };

export const VALORI_VUOTI: ValoriScheda = {
  nome: "",
  categoria: "",
  descrizione: "",
  confezione: "",
  prezzo: "",
  canale_vendita: "",
};

function testo(cosa: string, massimo: number) {
  return z
    .string()
    .trim()
    .min(1, { error: `Scrivi ${cosa}.` })
    .max(massimo, { error: `Al massimo ${massimo} caratteri.` });
}

const MESSAGGIO_PREZZO = "Scrivi un prezzo maggiore di zero, per esempio 14,90.";

/** Lo schema di ProdottoInput dell'API, con messaggi in italiano. */
export const schemaProdotto = z.object({
  nome: testo("il nome del prodotto", 120),
  categoria: z.enum(["food", "beauty", "altro"], { error: "Scegli una categoria." }),
  descrizione: testo("una descrizione", 2000),
  confezione: testo("com'è la confezione", 300),
  prezzo_indicativo: z.number({ error: MESSAGGIO_PREZZO }).positive({ error: MESSAGGIO_PREZZO }),
  canale_vendita: testo("dove lo venderai", 120),
  immagine_url: z.string().nullable().optional(),
});

/**
 * "14,90", "14.90" o "€ 14" diventano un numero con al massimo due decimali.
 * Restituisce null se il testo non è un prezzo.
 */
export function leggiPrezzo(testoPrezzo: string): number | null {
  const pulito = testoPrezzo.replace(/[€\s]/g, "").replace(",", ".");
  if (!/^\d+(\.\d{1,2})?$/.test(pulito)) return null;
  const prezzo = Number(pulito);
  return prezzo > 0 ? prezzo : null;
}

/** Il prezzo nel formato italiano usato nel form: 14.9 → "14,90", 14 → "14". */
export function scriviPrezzo(prezzo: number): string {
  return Number.isInteger(prezzo) ? String(prezzo) : prezzo.toFixed(2).replace(".", ",");
}

/** I valori del form a partire dalla scheda salvata sull'API. */
export function valoriDaProdotto(prodotto: Prodotto): ValoriScheda {
  return {
    nome: prodotto.nome,
    categoria: prodotto.categoria,
    descrizione: prodotto.descrizione,
    confezione: prodotto.confezione,
    prezzo: scriviPrezzo(prodotto.prezzo_indicativo),
    canale_vendita: prodotto.canale_vendita,
  };
}

function campoDelForm(campoApi: PropertyKey | undefined): CampoScheda | null {
  if (campoApi === "prezzo_indicativo") return "prezzo";
  const campi: readonly PropertyKey[] = Object.keys(VALORI_VUOTI);
  return campi.includes(campoApi ?? "") ? (campoApi as CampoScheda) : null;
}

/**
 * Valida la scheda. Se è valida restituisce il corpo da mandare all'API;
 * altrimenti un messaggio per ogni campo da correggere.
 * `immagineUrl` conserva la foto già salvata: il form non la modifica.
 */
export function verificaScheda(valori: ValoriScheda, immagineUrl: string | null = null): EsitoScheda {
  const risultato = schemaProdotto.safeParse({
    nome: valori.nome,
    categoria: valori.categoria === "" ? undefined : valori.categoria,
    descrizione: valori.descrizione,
    confezione: valori.confezione,
    prezzo_indicativo: leggiPrezzo(valori.prezzo) ?? undefined,
    canale_vendita: valori.canale_vendita,
    immagine_url: immagineUrl,
  });
  if (risultato.success) {
    return { valida: true, prodotto: { ...risultato.data, immagine_url: immagineUrl } };
  }

  const errori: ErroriScheda = {};
  for (const problema of risultato.error.issues) {
    const campo = campoDelForm(problema.path[0]);
    if (campo && !errori[campo]) errori[campo] = problema.message;
  }
  return { valida: false, errori };
}

/** La scheda pronta per l'API, oppure null se non è ancora valida. */
export function prodottoValido(
  valori: ValoriScheda,
  immagineUrl: string | null = null,
): ProdottoInput | null {
  const esito = verificaScheda(valori, immagineUrl);
  return esito.valida ? esito.prodotto : null;
}

/** Controlla nelle server action i dati arrivati dal browser, che non sono affidabili. */
export function verificaProdotto(dati: unknown): ProdottoInput | null {
  const risultato = schemaProdotto.safeParse(dati);
  if (!risultato.success) return null;
  return { ...risultato.data, immagine_url: risultato.data.immagine_url ?? null };
}

/** Due schede sono uguali se l'API salverebbe gli stessi dati. */
export function stessoProdotto(a: ProdottoInput, b: ProdottoInput): boolean {
  return (
    a.nome === b.nome &&
    a.categoria === b.categoria &&
    a.descrizione === b.descrizione &&
    a.confezione === b.confezione &&
    a.prezzo_indicativo === b.prezzo_indicativo &&
    a.canale_vendita === b.canale_vendita &&
    (a.immagine_url ?? null) === (b.immagine_url ?? null)
  );
}

/** Il nome mostrato per una categoria, per esempio nell'anteprima. */
export function etichettaCategoria(categoria: Categoria | ""): string | null {
  return CATEGORIE.find((c) => c.valore === categoria)?.etichetta ?? null;
}

/** Il risultato di un salvataggio della scheda, restituito dalle server action. */
export type EsitoSalvataggio = { salvato: true } | { salvato: false; messaggio: string };
