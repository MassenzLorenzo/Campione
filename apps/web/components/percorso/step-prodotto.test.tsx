import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import type { ProdottoInput } from "@/lib/api/tipi";
import { chiaveBozza } from "@/lib/prodotto/bozza";
import { ATTESA_SALVATAGGIO_MS } from "@/lib/prodotto/salvataggio";
import type { EsitoSalvataggio, ValoriScheda } from "@/lib/prodotto/scheda";
import { ID_FORM_PRODOTTO, StepProdotto } from "./step-prodotto";

const TEST_ID = "t1";
const CHIAVE = chiaveBozza(TEST_ID);

const VALIDI: ValoriScheda = {
  nome: "Crema mani",
  categoria: "beauty",
  descrizione: "Crema mani nutriente",
  confezione: "Tubetto da 75 ml",
  prezzo: "14",
  canale_vendita: "Negozio online",
};

type Salva = (prodotto: ProdottoInput) => Promise<EsitoSalvataggio>;

/** Una promessa da risolvere a mano: simula un salvataggio lento. */
function salvataggioInSospeso() {
  let risolvi: (esito: EsitoSalvataggio) => void = () => {};
  const promessa = new Promise<EsitoSalvataggio>((r) => {
    risolvi = r;
  });
  return { promessa, risolvi };
}

function mostra(props: { iniziali?: ValoriScheda; salva?: Salva; avanza?: Salva } = {}) {
  return render(
    <StepProdotto
      testId={TEST_ID}
      iniziali={props.iniziali ?? VALIDI}
      immagineUrl={null}
      salva={props.salva ?? vi.fn<Salva>(async () => ({ salvato: true }))}
      avanza={props.avanza ?? vi.fn<Salva>(async () => ({ salvato: true }))}
    />,
  );
}

function scrivi(campo: string, valore: string) {
  fireEvent.change(document.querySelector(`[name=${campo}]`) as Element, {
    target: { value: valore },
  });
}

function bozzaSalvata(): Record<string, string> | null {
  const testo = window.localStorage.getItem(CHIAVE);
  return testo === null ? null : (JSON.parse(testo) as Record<string, string>);
}

/** Fa scadere l'attesa del salvataggio automatico e lascia girare le promesse. */
async function aspettaSalvataggio() {
  await act(async () => {
    vi.advanceTimersByTime(ATTESA_SALVATAGGIO_MS);
  });
}

beforeEach(() => {
  vi.useFakeTimers();
  window.localStorage.clear();
});

afterEach(() => {
  cleanup();
  vi.useRealTimers();
});

describe("StepProdotto", () => {
  it("salva la bozza nel browser e la riprende quando si riapre la pagina", async () => {
    const vuoti: ValoriScheda = { ...VALIDI, nome: "" };
    const { unmount } = mostra({ iniziali: vuoti });

    await act(async () => scrivi("descrizione", "Crema mani al fico"));
    expect(bozzaSalvata()?.descrizione).toBe("Crema mani al fico");

    unmount();
    mostra({ iniziali: vuoti });
    await act(async () => {});
    expect(screen.getByLabelText("Descrizione")).toHaveProperty("value", "Crema mani al fico");
  });

  it("non segna come salvata una modifica fatta durante il salvataggio (caso di #69)", async () => {
    const lento = salvataggioInSospeso();
    const salva = vi.fn<Salva>(() => lento.promessa);
    mostra({ salva });

    await act(async () => scrivi("nome", "Crema mani al fico"));
    await aspettaSalvataggio();
    expect(salva).toHaveBeenCalledTimes(1);

    // Mentre il server risponde, la persona svuota il nome: la scheda non è più completa.
    await act(async () => scrivi("nome", ""));
    await act(async () => lento.risolvi({ salvato: true }));

    expect(screen.getByText(/completa i campi/)).toBeTruthy();
    expect(screen.queryByText("Tutte le modifiche sono salvate.")).toBeNull();
    expect(bozzaSalvata()?.nome).toBe("");
  });

  it("dopo un salvataggio senza altre modifiche cancella la bozza", async () => {
    const salva = vi.fn<Salva>(async () => ({ salvato: true }));
    mostra({ salva });

    await act(async () => scrivi("nome", "Crema mani al fico"));
    await aspettaSalvataggio();

    expect(screen.getByText("Tutte le modifiche sono salvate.")).toBeTruthy();
    expect(bozzaSalvata()).toBeNull();
  });

  it("con la scheda incompleta Avanti non salva e mostra l'errore del campo", async () => {
    const avanza = vi.fn<Salva>(async () => ({ salvato: true }));
    mostra({ iniziali: { ...VALIDI, nome: "" }, avanza });

    await act(async () => {
      fireEvent.submit(document.getElementById(ID_FORM_PRODOTTO) as HTMLFormElement);
    });

    expect(avanza).not.toHaveBeenCalled();
    expect(screen.getByLabelText("Nome del prodotto").getAttribute("aria-invalid")).toBe("true");
  });

  it("se Avanti non riesce a salvare mostra il messaggio e tiene la bozza", async () => {
    const avanza = vi.fn<Salva>(async () => ({ salvato: false, messaggio: "Server non raggiungibile" }));
    mostra({ avanza });

    await act(async () => {
      fireEvent.submit(document.getElementById(ID_FORM_PRODOTTO) as HTMLFormElement);
    });

    expect(avanza).toHaveBeenCalledTimes(1);
    expect(screen.getByRole("alert").textContent).toBe("Server non raggiungibile");
    expect(bozzaSalvata()?.nome).toBe(VALIDI.nome);
  });
});
