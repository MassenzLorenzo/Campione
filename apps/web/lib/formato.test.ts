import { describe, expect, it } from "vitest";
import {
  formatta,
  formattaEuro,
  formattaIntervallo,
  formattaPercentuale,
  formattaPezzi,
} from "./formato";

// Intl separa numero e simbolo con uno spazio non divisibile: lo normalizziamo.
const spazi = (testo: string) => testo.replace(/\s/g, " ");

describe("formato", () => {
  it("scrive gli euro senza centesimi quando non servono", () => {
    expect(spazi(formattaEuro(14))).toBe("14 €");
    expect(spazi(formattaEuro(9.8))).toBe("9,80 €");
  });

  it("usa il punto per le migliaia e il meno per le perdite", () => {
    expect(spazi(formattaEuro(10700))).toBe("10.700 €");
    expect(spazi(formattaEuro(-4000))).toBe("-4.000 €");
  });

  it("arrotonda le percentuali all'intero", () => {
    expect(formattaPercentuale(42)).toBe("42%");
    expect(formattaPercentuale(41.6)).toBe("42%");
  });

  it("scrive i pezzi con il separatore delle migliaia", () => {
    expect(formattaPezzi(409)).toBe("409 pezzi");
    expect(formattaPezzi(1500)).toBe("1.500 pezzi");
  });

  it("scrive un intervallo nel formato scelto", () => {
    expect(formattaIntervallo({ min: 36, max: 48 }, "percentuale")).toBe(
      "tra 36% e 48%",
    );
    expect(spazi(formattaIntervallo({ min: 9.3, max: 10.3 }, "euro"))).toBe(
      "tra 9,30 € e 10,30 €",
    );
  });

  it("rifiuta un intervallo con il minimo sopra il massimo", () => {
    expect(() => formattaIntervallo({ min: 50, max: 40 }, "numero")).toThrow();
  });

  it("sceglie il formato giusto", () => {
    expect(formatta(42, "percentuale")).toBe("42%");
    expect(formatta(409, "pezzi")).toBe("409 pezzi");
  });
});
