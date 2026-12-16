import { describe, expect, it } from "vitest";
import {
  chiaveBanda,
  descriviValore,
  serieConBanda,
  unisciSerie,
  type SerieGrafico,
} from "./grafico";

const prezzo14: SerieGrafico = {
  id: "p14",
  etichetta: "14 €",
  colore: "blu",
  punti: [
    { x: 500, valore: 900, banda: [650, 1150] },
    { x: 0, valore: -4000, banda: [-4000, -4000] },
  ],
};

const prezzo12: SerieGrafico = {
  id: "p12",
  etichetta: "12 €",
  colore: "grigio",
  tratteggiata: true,
  punti: [
    { x: 0, valore: -4000 },
    { x: 250, valore: -2025 },
  ],
};

describe("unisciSerie", () => {
  it("mette i punti di tutte le serie in righe ordinate per x", () => {
    const righe = unisciSerie([prezzo14, prezzo12]);
    expect(righe.map((r) => r.x)).toEqual([0, 250, 500]);
    expect(righe[0]).toEqual({
      x: 0,
      p14: -4000,
      [chiaveBanda("p14")]: [-4000, -4000],
      p12: -4000,
    });
  });

  it("lascia fuori da una riga le serie senza punto in quella x", () => {
    const righe = unisciSerie([prezzo14, prezzo12]);
    expect(righe[1]).toEqual({ x: 250, p12: -2025 });
    expect(righe[2]).toEqual({
      x: 500,
      p14: 900,
      [chiaveBanda("p14")]: [650, 1150],
    });
  });

  it("rifiuta due serie con lo stesso id", () => {
    expect(() => unisciSerie([prezzo14, { ...prezzo12, id: "p14" }])).toThrow(
      /stesso id/,
    );
  });

  it("rifiuta un valore fuori dalla sua banda", () => {
    const sbagliata: SerieGrafico = {
      ...prezzo14,
      punti: [{ x: 0, valore: 60, banda: [40, 50] }],
    };
    expect(() => unisciSerie([sbagliata])).toThrow(/dentro la banda/);
  });
});

describe("descriviValore", () => {
  it("scrive un valore singolo o una banda nel formato dell'asse", () => {
    expect(descriviValore(42, "percentuale")).toBe("42%");
    expect(descriviValore([36, 48], "percentuale")).toBe("tra 36% e 48%");
  });

  it("restituisce un testo vuoto per un valore che non sa leggere", () => {
    expect(descriviValore("ciao", "numero")).toBe("");
    expect(descriviValore([1, 2, 3], "numero")).toBe("");
    expect(descriviValore(undefined, "numero")).toBe("");
  });
});

describe("serieConBanda", () => {
  it("dice se almeno un punto ha la banda", () => {
    expect(serieConBanda(prezzo14)).toBe(true);
    expect(serieConBanda(prezzo12)).toBe(false);
  });
});
