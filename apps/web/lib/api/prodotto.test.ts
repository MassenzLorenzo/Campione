import { afterEach, describe, expect, it, vi } from "vitest";
import type { ProdottoInput } from "./tipi";
import { MESSAGGIO_SCHEDA_NON_VALIDA, creaTest, modificaProdotto } from "./prodotto";
import { MESSAGGIO_NON_RAGGIUNGIBILE, MESSAGGIO_RISPOSTA_STRANA } from "./richiesta";

const PRODOTTO: ProdottoInput = {
  nome: "Crema",
  categoria: "beauty",
  descrizione: "Crema mani",
  confezione: "Tubetto",
  prezzo_indicativo: 14,
  canale_vendita: "Online",
  immagine_url: null,
};

const TEST = { id: "t1", step_corrente: 1, prezzo_scelto: null, prodotto: { ...PRODOTTO, id: "p1" } };

function rispondi(status: number, body: unknown) {
  const fetchFinto = vi.fn(async () => Response.json(body, { status }));
  vi.stubGlobal("fetch", fetchFinto);
  return fetchFinto;
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("client della scheda prodotto", () => {
  it("crea il test con POST /test", async () => {
    const fetchFinto = rispondi(201, TEST);

    expect(await creaTest(PRODOTTO)).toEqual({ esito: "ok", dati: TEST });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test",
      expect.objectContaining({ method: "POST", body: JSON.stringify(PRODOTTO) }),
    );
  });

  it("modifica la scheda con PUT /test/{id}/prodotto", async () => {
    const fetchFinto = rispondi(200, TEST.prodotto);

    expect(await modificaProdotto("t 1", PRODOTTO)).toEqual({ esito: "ok", dati: TEST.prodotto });
    expect(fetchFinto).toHaveBeenCalledWith(
      "http://localhost:8000/test/t%201/prodotto",
      expect.objectContaining({ method: "PUT" }),
    );
  });

  it("riconosce un test che non esiste", async () => {
    rispondi(404, { detail: "Test non trovato." });

    expect(await modificaProdotto("t1", PRODOTTO)).toEqual({ esito: "non-trovato" });
  });

  it("spiega una scheda rifiutata dall'API", async () => {
    rispondi(422, { detail: [] });

    expect(await creaTest(PRODOTTO)).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_SCHEDA_NON_VALIDA,
    });
  });

  it("non accetta una risposta senza id", async () => {
    rispondi(200, { ok: true });

    expect(await creaTest(PRODOTTO)).toEqual({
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

    expect(await creaTest(PRODOTTO)).toEqual({
      esito: "errore",
      messaggio: MESSAGGIO_NON_RAGGIUNGIBILE,
    });
  });
});
