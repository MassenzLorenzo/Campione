import { describe, expect, it } from "vitest";
import {
  costi,
  curvaPrezzo,
  margini,
  prezzo,
  risposte,
  scenari,
  serieGuadagno,
  target,
} from "./dati-finti";

// I dati sono finti, ma tra uno step e l'altro devono tornare.

const somma = (valori: readonly number[]) => valori.reduce((a, b) => a + b, 0);

function marginePerPezzo(prezzoVendita: number, costoPerPezzo: number): number {
  const commissioni = (prezzoVendita * costi.commissioniPercento) / 100;
  return Math.round((prezzoVendita - costoPerPezzo - commissioni) * 100) / 100;
}

describe("dati finti della demo", () => {
  it("sì, forse e no fanno 100%", () => {
    expect(somma([risposte.si.valore, risposte.forse.valore, risposte.no.valore])).toBe(100);
  });

  it("i profili per età e per zona fanno il totale dei clienti simulati", () => {
    expect(somma(target.perEta.map((g) => g.profili))).toBe(target.clientiSimulati);
    expect(somma(target.perZona.map((g) => g.profili))).toBe(target.clientiSimulati);
  });

  it("la curva del prezzo, lo step 4 e lo scenario A dicono lo stesso al prezzo scelto", () => {
    const punto = curvaPrezzo.find((p) => p.x === prezzo.scelto);
    expect(punto?.valore).toBe(prezzo.siAlPrezzoScelto.valore);
    expect(risposte.si).toEqual(prezzo.siAlPrezzoScelto);
    expect(scenari.find((s) => s.attuale)?.si).toEqual(risposte.si);
  });

  it("margine e pareggio vengono dai costi", () => {
    expect(marginePerPezzo(costi.prezzo, costi.costoPerPezzo)).toBe(margini.perPezzo);
    expect(marginePerPezzo(costi.prezzo, costi.costoPerPezzoIntervallo.max)).toBe(
      margini.perPezzoIntervallo.min,
    );
    expect(Math.ceil(costi.costiDiLancio / margini.perPezzo)).toBe(margini.pareggio);
    expect(Math.ceil(costi.costiDiLancio / margini.perPezzoIntervallo.max)).toBe(
      margini.pareggioIntervallo.min,
    );
    expect(Math.ceil(costi.costiDiLancio / margini.perPezzoIntervallo.min)).toBe(
      margini.pareggioIntervallo.max,
    );
  });

  it("ogni punto del grafico dei guadagni è margine × pezzi − costi di lancio", () => {
    for (const serie of serieGuadagno) {
      const prezzoSerie = Number(serie.id.replace("prezzo-", ""));
      const margine = marginePerPezzo(prezzoSerie, costi.costoPerPezzo);
      for (const punto of serie.punti) {
        expect(punto.valore).toBeCloseTo(margine * punto.x - costi.costiDiLancio, 6);
      }
    }
  });

  it("il pareggio di ogni scenario viene dal suo prezzo", () => {
    for (const scenario of scenari) {
      const margine = marginePerPezzo(scenario.prezzo, costi.costoPerPezzo);
      expect(Math.ceil(costi.costiDiLancio / margine)).toBe(scenario.pareggio);
    }
  });
});
