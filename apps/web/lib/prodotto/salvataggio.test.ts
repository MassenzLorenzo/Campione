import { describe, expect, it } from "vitest";
import { statoDopoModifica, statoDopoSalvataggio, testoStato } from "./salvataggio";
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

describe("statoDopoSalvataggio", () => {
  const salvato = prodottoValido(VALIDI);
  if (salvato === null) throw new Error("VALIDI deve essere una scheda valida");

  it("cancella la bozza se il form è ancora uguale alla scheda salvata", () => {
    expect(statoDopoSalvataggio(VALIDI, salvato, null)).toEqual({
      stato: { tipo: "salvato" },
      cancellaBozza: true,
    });
  });

  it("tiene la bozza se l'utente ha cambiato la scheda durante il salvataggio", () => {
    const dopo = statoDopoSalvataggio({ ...VALIDI, prezzo: "15" }, salvato, null);
    expect(dopo.cancellaBozza).toBe(false);
    expect(dopo.stato.tipo).toBe("da-salvare");
  });

  it("tiene la bozza se nel frattempo la scheda è diventata incompleta", () => {
    expect(statoDopoSalvataggio({ ...VALIDI, nome: "" }, salvato, null)).toEqual({
      stato: { tipo: "incompleta" },
      cancellaBozza: false,
    });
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
