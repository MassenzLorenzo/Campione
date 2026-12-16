import { afterEach, describe, expect, it, vi } from "vitest";
import { targetFinto } from "./dati-finti";
import { MESSAGGIO_NON_RAGGIUNGIBILE, MESSAGGIO_RISPOSTA_STRANA } from "./richiesta";
import { aggiornaTarget, leggiTarget } from "./target";

function rispondi(status: number, body: unknown) {
  const fetchFinto = vi.fn(async () => Response.json(body, { status }));
  vi.stubGlobal("fetch", fetchFinto);
  return fetchFinto;
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("client del target", () => {
  it("legge il target salvato", async () => {
    const fetchFinto = rispondi(200, targetFinto);

    expect(await leggiTarget("t1")).toEqual({ esito: "ok", dati: targetFinto });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test/t1/target",
      expect.objectContaining({ cache: "no-store" }),
    );
  });

  it("salva il target con PUT e restituisce il riepilogo", async () => {
    const fetchFinto = rispondi(200, targetFinto);
    const scelta = {
      fasce_eta: ["35-44" as const],
      sessi: [],
      ripartizioni: [],
      quinti_reddito: [],
    };

    expect(await aggiornaTarget("t1", scelta)).toEqual({ esito: "ok", dati: targetFinto });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test/t1/target",
      expect.objectContaining({ method: "PUT", body: JSON.stringify(scelta) }),
    );
  });

  it("riconosce un test che non esiste", async () => {
    rispondi(404, { detail: "Test non trovato" });

    expect(await leggiTarget("t1")).toEqual({ esito: "non-trovato" });
  });

  it("trasforma una scelta rifiutata dall'API in un messaggio", async () => {
    rispondi(422, { detail: [] });

    expect(await aggiornaTarget("t1", { ...targetFinto, sessi: [] })).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_RISPOSTA_STRANA,
    });
  });

  it("non accetta una risposta che non è un target", async () => {
    rispondi(200, { ...targetFinto, per_eta: [{ etichetta: "18–24 anni" }] });

    expect(await leggiTarget("t1")).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_RISPOSTA_STRANA,
    });
  });

  it("dice quando il server non risponde", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async () => {
        throw new TypeError("fetch failed");
      }),
    );

    expect(await leggiTarget("t1")).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_NON_RAGGIUNGIBILE,
    });
  });
});
