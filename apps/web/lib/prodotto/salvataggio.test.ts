import { describe, expect, it } from "vitest";
import { statoDopoModifica, testoStato } from "./salvataggio";
import { VALORI_VUOTI, prodottoValido, type ValoriScheda } from "./scheda";

const VALIDI: ValoriScheda = {
  nome: "Crema",
  categoria: "beauty",
  descrizione: "Crema mani",
  confezione: "Tubetto",
  prezzo: "14",
  canale_vendita: "Online",
};

describe("statoDopoModifica", () => {
  it("non salva sull'API una scheda incompleta", () => {
    expect(statoDopoModifica(VALORI_VUOTI, null, null)).toEqual({ tipo: "incompleta" });
  });

  it("salva una scheda valida mai salvata", () => {
    expect(statoDopoModifica(VALIDI, null, null)).toEqual({
      tipo: "da-salvare",
      prodotto: prodottoValido(VALIDI),
    });
  });

  it("non risalva una scheda uguale a quella già salvata", () => {
    expect(statoDopoModifica(VALIDI, prodottoValido(VALIDI), null)).toEqual({ tipo: "salvato" });
  });

  it("ignora spazi in più che l'API non salverebbe", () => {
    const conSpazi = { ...VALIDI, nome: " Crema " };
    expect(statoDopoModifica(conSpazi, prodottoValido(VALIDI), null)).toEqual({ tipo: "salvato" });
  });

  it("salva quando la scheda cambia", () => {
    const stato = statoDopoModifica({ ...VALIDI, prezzo: "15" }, prodottoValido(VALIDI), null);
    expect(stato.tipo).toBe("da-salvare");
  });
});

describe("testoStato", () => {
  it("per un test nuovo spiega che il test si crea con Avanti", () => {
    expect(testoStato({ tipo: "salvato" }, true)).toContain("Avanti");
  });

  it("mostra il messaggio d'errore del salvataggio", () => {
    expect(testoStato({ tipo: "errore", messaggio: "Server giù" }, false)).toBe("Server giù");
  });
});
