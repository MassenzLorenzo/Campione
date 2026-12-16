import { describe, expect, it } from "vitest";
import {
  FASI,
  STEP,
  contatoreStep,
  nomeFase,
  stepDellaFase,
  trovaStep,
} from "./percorso";

describe("percorso", () => {
  it("ha 8 step numerati da 1 a 8, in ordine", () => {
    expect(STEP.map((s) => s.numero)).toEqual([1, 2, 3, 4, 5, 6, 7, 8]);
  });

  it("divide gli step nelle 4 fasi del flusso finale", () => {
    expect(FASI.map((f) => f.nome)).toEqual([
      "Prepara",
      "Simula",
      "Verifica",
      "Decidi",
    ]);
    expect(stepDellaFase("prepara").map((s) => s.numero)).toEqual([1, 2]);
    expect(stepDellaFase("simula").map((s) => s.numero)).toEqual([3, 4, 5]);
    expect(stepDellaFase("verifica").map((s) => s.numero)).toEqual([6]);
    expect(stepDellaFase("decidi").map((s) => s.numero)).toEqual([7, 8]);
  });

  it("segna come manuali solo gli step 6 e 8", () => {
    expect(STEP.filter((s) => s.manuale).map((s) => s.numero)).toEqual([6, 8]);
  });

  it("trova uno step e il nome della sua fase", () => {
    const step = trovaStep(4);
    expect(step.titolo).toBe("Lo compreresti?");
    expect(nomeFase(step.fase)).toBe("Simula");
  });

  it("scrive il contatore con due cifre", () => {
    expect(contatoreStep(1)).toBe("01 / 08");
    expect(contatoreStep(7)).toBe("07 / 08");
  });
});
