import { describe, expect, it } from "vitest";
import type { Target } from "@/lib/api/tipi";
import { targetFinto } from "@/lib/api/dati-finti";
import {
  GRUPPO_AREA,
  GRUPPO_ETA,
  GRUPPO_REDDITO,
  GRUPPO_SESSO,
  PROFILI_MINIMI_GRUPPO,
  TARGET_ITALIA,
  cambiaOpzione,
  eTuttaItalia,
  gruppiConPochiProfili,
  larghezzaBarra,
  personeInParole,
  quotaInParole,
  sceltaDelTarget,
} from "./target";

const valori = <V>(gruppo: { opzioni: readonly { valore: V }[] }): V[] =>
  gruppo.opzioni.map((o) => o.valore);

describe("opzioni del target", () => {
  it("coprono tutti i valori del panel Istat", () => {
    expect(valori(GRUPPO_ETA)).toHaveLength(7);
    expect(valori(GRUPPO_SESSO)).toEqual(["F", "M"]);
    expect(valori(GRUPPO_AREA)).toHaveLength(5);
    expect(valori(GRUPPO_REDDITO)).toEqual([1, 2, 3, 4, 5]);
  });

  it("partono da tutta Italia", () => {
    expect(eTuttaItalia(TARGET_ITALIA)).toBe(true);
    expect(eTuttaItalia({ ...TARGET_ITALIA, sessi: ["F"] })).toBe(false);
  });
});

describe("cambiaOpzione", () => {
  const tutte = valori(GRUPPO_AREA);

  it("aggiunge un'opzione tenendo l'ordine dei selettori", () => {
    expect(cambiaOpzione(["sud"], "nord-ovest", tutte)).toEqual(["nord-ovest", "sud"]);
  });

  it("toglie un'opzione già scelta", () => {
    expect(cambiaOpzione(["nord-ovest", "sud"], "sud", tutte)).toEqual(["nord-ovest"]);
  });

  it("torna a 'tutti' quando si scelgono tutte le opzioni", () => {
    const quasiTutte = tutte.filter((t) => t !== "isole");
    expect(cambiaOpzione(quasiTutte, "isole", tutte)).toEqual([]);
  });

  it("partendo da 'tutti' sceglie solo l'opzione premuta", () => {
    expect(cambiaOpzione([], "centro", tutte)).toEqual(["centro"]);
  });
});

describe("riepilogo", () => {
  it("toglie dal target il riepilogo dell'API", () => {
    expect(sceltaDelTarget(targetFinto)).toEqual({
      fasce_eta: targetFinto.fasce_eta,
      sessi: targetFinto.sessi,
      ripartizioni: targetFinto.ripartizioni,
      quinti_reddito: targetFinto.quinti_reddito,
    });
  });

  it("segnala i gruppi con meno profili della soglia dell'ADR 0006", () => {
    const target: Target = {
      ...targetFinto,
      per_eta: [
        { etichetta: "18–24 anni", profili: PROFILI_MINIMI_GRUPPO - 1 },
        { etichetta: "25–34 anni", profili: PROFILI_MINIMI_GRUPPO },
      ],
      per_area: [
        { etichetta: "Isole", profili: 12 },
        { etichetta: "Sud", profili: 0 },
      ],
    };
    expect(gruppiConPochiProfili(target).map((g) => g.etichetta)).toEqual([
      "18–24 anni",
      "Isole",
    ]);
  });

  it("misura le barre rispetto al gruppo più numeroso", () => {
    const gruppi = [
      { etichetta: "a", profili: 50 },
      { etichetta: "b", profili: 100 },
    ];
    expect(larghezzaBarra(50, gruppi)).toBe(50);
    expect(larghezzaBarra(100, gruppi)).toBe(100);
    expect(larghezzaBarra(0, [])).toBe(0);
  });

  it("scrive persone e quota in parole", () => {
    expect(personeInParole(15_916_412)).toBe("15,9 milioni");
    expect(personeInParole(850_000)).toBe("850.000");
    expect(quotaInParole(34.9)).toBe("34,9%");
    expect(quotaInParole(0.4)).toBe("0,4%");
  });
});
