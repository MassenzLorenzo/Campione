import { describe, expect, it } from "vitest";
import type { Prodotto } from "@/lib/api/tipi";
import {
  VALORI_VUOTI,
  etichettaCategoria,
  leggiPrezzo,
  prodottoValido,
  scriviPrezzo,
  stessoProdotto,
  valoriDaProdotto,
  verificaProdotto,
  verificaScheda,
  type ValoriScheda,
} from "./scheda";

const VALIDI: ValoriScheda = {
  nome: " Crema mani al fico ",
  categoria: "beauty",
  descrizione: "Crema mani nutriente",
  confezione: "Tubetto da 75 ml",
  prezzo: "14,90",
  canale_vendita: "Profumerie",
};

describe("leggiPrezzo", () => {
  it.each([
    ["14,90", 14.9],
    ["14.90", 14.9],
    ["€ 14", 14],
    [" 7,5 ", 7.5],
  ])("legge %s", (testo, atteso) => {
    expect(leggiPrezzo(testo)).toBe(atteso);
  });

  it.each(["", "0", "0,00", "-3", "abc", "14,999", "1.234,50"])("rifiuta %s", (testo) => {
    expect(leggiPrezzo(testo)).toBeNull();
  });
});

describe("scriviPrezzo", () => {
  it("scrive il prezzo come lo scrive un italiano", () => {
    expect(scriviPrezzo(14.9)).toBe("14,90");
    expect(scriviPrezzo(14)).toBe("14");
  });

  it("torna allo stesso numero quando lo si rilegge", () => {
    expect(leggiPrezzo(scriviPrezzo(7.5))).toBe(7.5);
  });
});

describe("verificaScheda", () => {
  it("prepara il corpo per l'API, senza spazi in più", () => {
    expect(verificaScheda(VALIDI)).toEqual({
      valida: true,
      prodotto: {
        nome: "Crema mani al fico",
        categoria: "beauty",
        descrizione: "Crema mani nutriente",
        confezione: "Tubetto da 75 ml",
        prezzo_indicativo: 14.9,
        canale_vendita: "Profumerie",
        immagine_url: null,
      },
    });
  });

  it("conserva la foto già salvata", () => {
    const esito = verificaScheda(VALIDI, "https://esempio.it/foto.jpg");
    expect(esito.valida && esito.prodotto.immagine_url).toBe("https://esempio.it/foto.jpg");
  });

  it("dà un messaggio per ogni campo vuoto", () => {
    const esito = verificaScheda(VALORI_VUOTI);
    expect(esito).toEqual({
      valida: false,
      errori: {
        nome: "Scrivi il nome del prodotto.",
        categoria: "Scegli una categoria.",
        descrizione: "Scrivi una descrizione.",
        confezione: "Scrivi com'è la confezione.",
        prezzo: "Scrivi un prezzo maggiore di zero, per esempio 14,90.",
        canale_vendita: "Scrivi dove lo venderai.",
      },
    });
  });

  it("considera vuoto un campo fatto solo di spazi", () => {
    const esito = verificaScheda({ ...VALIDI, nome: "   " });
    expect(esito).toEqual({ valida: false, errori: { nome: "Scrivi il nome del prodotto." } });
  });

  it("rispetta le lunghezze massime dell'API", () => {
    expect(verificaScheda({ ...VALIDI, nome: "a".repeat(120) }).valida).toBe(true);
    expect(verificaScheda({ ...VALIDI, nome: "a".repeat(121) })).toEqual({
      valida: false,
      errori: { nome: "Al massimo 120 caratteri." },
    });
    expect(verificaScheda({ ...VALIDI, descrizione: "a".repeat(2001) }).valida).toBe(false);
    expect(verificaScheda({ ...VALIDI, confezione: "a".repeat(301) }).valida).toBe(false);
    expect(verificaScheda({ ...VALIDI, canale_vendita: "a".repeat(121) }).valida).toBe(false);
  });

  it("rifiuta un prezzo non valido", () => {
    expect(verificaScheda({ ...VALIDI, prezzo: "gratis" })).toEqual({
      valida: false,
      errori: { prezzo: "Scrivi un prezzo maggiore di zero, per esempio 14,90." },
    });
  });
});

describe("verificaProdotto", () => {
  const prodotto = {
    nome: "Crema",
    categoria: "beauty",
    descrizione: "Crema mani",
    confezione: "Tubetto",
    prezzo_indicativo: 14,
    canale_vendita: "Online",
  };

  it("accetta i dati validi arrivati dal browser", () => {
    expect(verificaProdotto(prodotto)).toEqual({ ...prodotto, immagine_url: null });
  });

  it.each([
    ["un oggetto qualsiasi", { a: 1 }],
    ["una categoria sconosciuta", { ...prodotto, categoria: "auto" }],
    ["un prezzo negativo", { ...prodotto, prezzo_indicativo: -1 }],
    ["un prezzo scritto come testo", { ...prodotto, prezzo_indicativo: "14" }],
    ["niente", null],
  ])("rifiuta %s", (_, dati) => {
    expect(verificaProdotto(dati)).toBeNull();
  });
});

describe("valoriDaProdotto", () => {
  it("riempie il form con la scheda salvata", () => {
    const salvato: Prodotto = {
      id: "p1",
      nome: "Crema",
      categoria: "beauty",
      descrizione: "Crema mani",
      confezione: "Tubetto",
      prezzo_indicativo: 14.9,
      canale_vendita: "Online",
      immagine_url: null,
    };
    const valori = valoriDaProdotto(salvato);
    expect(valori.prezzo).toBe("14,90");
    expect({ ...prodottoValido(valori), id: "p1" }).toEqual(salvato);
  });
});

describe("stessoProdotto", () => {
  const esito = verificaScheda(VALIDI);
  const base = esito.valida ? esito.prodotto : null;

  it("riconosce la stessa scheda", () => {
    expect(base && stessoProdotto(base, { ...base })).toBe(true);
  });

  it("vede una modifica", () => {
    expect(base && stessoProdotto(base, { ...base, prezzo_indicativo: 15 })).toBe(false);
  });
});

describe("etichettaCategoria", () => {
  it("dà il nome in italiano", () => {
    expect(etichettaCategoria("food")).toBe("Alimentari");
    expect(etichettaCategoria("")).toBeNull();
  });
});
