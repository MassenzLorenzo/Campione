import { describe, expect, it } from "vitest";
import {
  DESCRIZIONE_STEP,
  SCHERMATA_IN_ARRIVO,
  indirizzoStep,
  indirizzoTest,
  leggiNumeroStep,
  linkStep,
  stepApribile,
  stepFatti,
  stepRaggiunto,
  stepVicini,
} from "./navigazione";

describe("navigazione tra gli step di un test", () => {
  it("legge solo i numeri di step da 1 a 8", () => {
    expect(leggiNumeroStep("1")).toBe(1);
    expect(leggiNumeroStep("8")).toBe(8);
    for (const parametro of ["0", "9", "10", "01", "1.5", "", "a", " 3"]) {
      expect(leggiNumeroStep(parametro)).toBeNull();
    }
  });

  it("riconduce lo step salvato a uno step valido", () => {
    expect(stepRaggiunto(4)).toBe(4);
    expect(stepRaggiunto(0)).toBe(1);
    expect(stepRaggiunto(12)).toBe(8);
  });

  it("costruisce gli indirizzi del test e degli step", () => {
    expect(indirizzoTest("abc")).toBe("/test/abc");
    expect(indirizzoStep("abc", 3)).toBe("/test/abc/step/3");
    expect(indirizzoStep("a/b c", 1)).toBe("/test/a%2Fb%20c/step/1");
  });

  it("apre solo gli step già raggiunti", () => {
    expect(stepApribile(2, 4)).toBe(true);
    expect(stepApribile(4, 4)).toBe(true);
    expect(stepApribile(5, 4)).toBe(false);
  });

  it("considera fatti gli step prima di quello raggiunto", () => {
    expect(stepFatti(1)).toEqual([]);
    expect(stepFatti(4)).toEqual([1, 2, 3]);
  });

  it("dà allo Stepper i link dei soli step raggiunti", () => {
    expect(linkStep("t1", 3)).toEqual({
      1: "/test/t1/step/1",
      2: "/test/t1/step/2",
      3: "/test/t1/step/3",
    });
  });

  it("trova lo step precedente e il successivo, compresi i manuali", () => {
    expect(stepVicini(1)).toEqual({ precedente: null, successivo: 2 });
    expect(stepVicini(5)).toEqual({ precedente: 4, successivo: 6 });
    expect(stepVicini(8)).toEqual({ precedente: 7, successivo: null });
  });

  it("ha una descrizione e una issue per ogni step", () => {
    expect(Object.keys(DESCRIZIONE_STEP)).toHaveLength(8);
    expect(Object.keys(SCHERMATA_IN_ARRIVO)).toHaveLength(8);
  });
});
