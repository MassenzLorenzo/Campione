import { describe, expect, it } from "vitest";
import {
  SIGNIFICATO_AFFIDABILITA,
  nomeLivello,
  spiegazioneLivello,
  tacchePiene,
} from "./affidabilita";

describe("affidabilita", () => {
  it("colora tante tacche quanto il punteggio arrotondato", () => {
    expect(tacchePiene(6)).toBe(6);
    expect(tacchePiene(6.4)).toBe(6);
    expect(tacchePiene(6.5)).toBe(7);
  });

  it("resta tra 0 e 10 tacche", () => {
    expect(tacchePiene(-2)).toBe(0);
    expect(tacchePiene(14)).toBe(10);
  });

  it("ha un nome e una spiegazione semplice per ogni livello", () => {
    for (const livello of ["alta", "media", "bassa"] as const) {
      expect(nomeLivello(livello)).toBe(livello);
      expect(spiegazioneLivello(livello).length).toBeGreaterThan(20);
    }
  });

  it("ricorda che l'indice misura la stabilità, non la vicinanza alle persone vere", () => {
    expect(SIGNIFICATO_AFFIDABILITA).toContain("ripetendo la simulazione");
    expect(SIGNIFICATO_AFFIDABILITA).toContain("persone vere");
  });
});
