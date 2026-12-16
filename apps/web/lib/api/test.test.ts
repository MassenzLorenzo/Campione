import { afterEach, describe, expect, it, vi } from "vitest";
import {
  MESSAGGIO_NON_RAGGIUNGIBILE,
  MESSAGGIO_RISPOSTA_STRANA,
  aggiornaStep,
  leggiTest,
} from "./test";

const TEST = {
  id: "t1",
  step_corrente: 3,
  prezzo_scelto: null,
  prodotto: {
    id: "p1",
    nome: "Crema",
    categoria: "beauty",
    descrizione: "Crema viso",
    confezione: "Vasetto 50 ml",
    prezzo_indicativo: 19.9,
    canale_vendita: "online",
  },
};

function rispondi(status: number, body: unknown) {
  const fetchFinto = vi.fn(async () => Response.json(body, { status }));
  vi.stubGlobal("fetch", fetchFinto);
  return fetchFinto;
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("client del test", () => {
  it("legge il test", async () => {
    const fetchFinto = rispondi(200, TEST);

    expect(await leggiTest("t1")).toEqual({ esito: "ok", test: TEST });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test/t1",
      expect.objectContaining({ cache: "no-store" }),
    );
  });

  it("riconosce un test che non esiste", async () => {
    rispondi(404, { detail: "Test non trovato" });

    expect(await leggiTest("t1")).toEqual({ esito: "non-trovato" });
  });

  it("trasforma un errore del server in un messaggio", async () => {
    rispondi(500, {});

    expect(await leggiTest("t1")).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_RISPOSTA_STRANA,
    });
  });

  it("non accetta una risposta che non è un test", async () => {
    rispondi(200, { qualcosa: "altro" });

    expect(await leggiTest("t1")).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_RISPOSTA_STRANA,
    });
  });

  it("non lancia se il server non risponde", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async () => {
        throw new TypeError("fetch failed");
      }),
    );

    expect(await leggiTest("t1")).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_NON_RAGGIUNGIBILE,
    });
  });

  it("salva lo step con PUT /test/{id}/step", async () => {
    const fetchFinto = rispondi(200, { ...TEST, step_corrente: 4 });

    const esito = await aggiornaStep("t1", 4);

    expect(esito).toEqual({ esito: "ok", test: { ...TEST, step_corrente: 4 } });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test/t1/step",
      expect.objectContaining({ method: "PUT", body: JSON.stringify({ step: 4 }) }),
    );
  });
});
