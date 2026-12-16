import { describe, expect, it } from "vitest";
import {
  leggiStepDemo,
  linkStepDemo,
  stepDemoFatti,
  stepDemoVicini,
} from "./step-demo";

describe("step della demo", () => {
  it("accetta solo gli step con una pagina", () => {
    expect(leggiStepDemo("1")).toBe(1);
    expect(leggiStepDemo("7")).toBe(7);
    expect(leggiStepDemo("6")).toBeNull();
    expect(leggiStepDemo("8")).toBeNull();
  });

  it("rifiuta parametri che non sono una cifra", () => {
    for (const parametro of ["0", "01", "10", "-1", "1.0", "uno", ""]) {
      expect(leggiStepDemo(parametro)).toBeNull();
    }
  });

  it("salta lo step 6 tra il 5 e il 7", () => {
    expect(stepDemoVicini(5)).toEqual({ precedente: 4, successivo: 7 });
    expect(stepDemoVicini(7)).toEqual({ precedente: 5, successivo: null });
    expect(stepDemoVicini(1)).toEqual({ precedente: null, successivo: 2 });
  });

  it("allo step 7 considera fatti gli step demo precedenti, non il 6", () => {
    expect(stepDemoFatti(7)).toEqual([1, 2, 3, 4, 5]);
    expect(stepDemoFatti(1)).toEqual([]);
  });

  it("dà allo Stepper un indirizzo per ogni step demo e nessuno per 6 e 8", () => {
    const link = linkStepDemo();
    expect(link[3]).toBe("/demo/step/3");
    expect(link[6]).toBeUndefined();
    expect(link[8]).toBeUndefined();
  });
});
