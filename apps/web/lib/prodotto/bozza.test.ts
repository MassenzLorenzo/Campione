import { describe, expect, it } from "vitest";
import { chiaveBozza, leggiBozza, scriviBozza, stessiValori } from "./bozza";
import { VALORI_VUOTI, type ValoriScheda } from "./scheda";

const BOZZA: ValoriScheda = { ...VALORI_VUOTI, nome: "Crema", categoria: "beauty", prezzo: "14," };

describe("bozza nel browser", () => {
  it("ha una chiave per ogni test", () => {
    expect(chiaveBozza("t1")).not.toBe(chiaveBozza("t2"));
  });

  it("rilegge quello che ha scritto, anche se incompleto", () => {
    expect(leggiBozza(scriviBozza(BOZZA))).toEqual(BOZZA);
  });

  it.each([
    ["nessuna bozza", null],
    ["testo che non è JSON", "{rotto"],
    ["un valore che non è un oggetto", "42"],
    ["un campo mancante", JSON.stringify({ nome: "Crema" })],
    ["un campo che non è testo", JSON.stringify({ ...BOZZA, prezzo: 14 })],
    ["una categoria sconosciuta", JSON.stringify({ ...BOZZA, categoria: "auto" })],
  ])("ignora %s", (_, salvata) => {
    expect(leggiBozza(salvata)).toBeNull();
  });

  it("confronta i valori campo per campo", () => {
    expect(stessiValori(BOZZA, { ...BOZZA })).toBe(true);
    expect(stessiValori(BOZZA, { ...BOZZA, nome: "Altro" })).toBe(false);
  });
});
