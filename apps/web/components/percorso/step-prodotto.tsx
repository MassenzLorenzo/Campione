"use client";

import { useEffect, useRef, useState, useTransition } from "react";
import { useForm, useWatch, type Resolver, type FieldErrors } from "react-hook-form";
import { Chip } from "@/components/campione/chip";
import { Pannello } from "@/components/campione/pannello";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import type { ProdottoInput } from "@/lib/api/tipi";
import { chiaveBozza, leggiBozza, scriviBozza, stessiValori } from "@/lib/prodotto/bozza";
import { ESEMPI } from "@/lib/prodotto/esempi";
import {
  ATTESA_SALVATAGGIO_MS,
  statoDopoModifica,
  statoDopoSalvataggio,
  testoStato,
  type StatoSalvataggio,
} from "@/lib/prodotto/salvataggio";
import {
  CATEGORIE,
  VALORI_VUOTI,
  prodottoValido,
  verificaScheda,
  type CampoScheda,
  type EsitoSalvataggio,
  type ValoriScheda,
} from "@/lib/prodotto/scheda";
import { cn } from "@/lib/utils";
import { AnteprimaProdotto } from "./anteprima-prodotto";

/** L'id del form: il pulsante Avanti della navigazione lo invia con l'attributo `form`. */
export const ID_FORM_PRODOTTO = "scheda-prodotto";

const CLASSI_TEXTAREA =
  "min-h-24 w-full rounded-lg border border-input bg-transparent px-2.5 py-2 text-base outline-none focus-visible:border-ring focus-visible:ring-3 focus-visible:ring-ring/50 aria-invalid:border-destructive aria-invalid:ring-3 aria-invalid:ring-destructive/20 md:text-sm";

export interface StepProdottoProps {
  /** null: il test non esiste ancora (pagina /test/nuovo). */
  testId: string | null;
  iniziali: ValoriScheda;
  /** La foto già salvata: il form non la modifica, ma non deve cancellarla. */
  immagineUrl: string | null;
  /** Salvataggio automatico sull'API. Manca se il test non esiste ancora. */
  salva?: (prodotto: ProdottoInput) => Promise<EsitoSalvataggio>;
  /** Avanti: salva la scheda e apre lo step 2. */
  avanza: (prodotto: ProdottoInput) => Promise<EsitoSalvataggio>;
}

function resolverScheda(immagineUrl: string | null): Resolver<ValoriScheda> {
  return (valori) => {
    const esito = verificaScheda(valori, immagineUrl);
    if (esito.valida) return { values: valori, errors: {} };
    const errors: FieldErrors<ValoriScheda> = {};
    for (const [campo, messaggio] of Object.entries(esito.errori)) {
      errors[campo as CampoScheda] = { type: "validate", message: messaggio };
    }
    return { values: {}, errors };
  };
}

function haTesto(valori: ValoriScheda): boolean {
  return Object.values(valori).some((v) => v.trim() !== "");
}

function Errore({ id, messaggio }: { id: string; messaggio?: string }) {
  if (!messaggio) return null;
  return (
    <p id={id} className="text-sm text-destructive">
      {messaggio}
    </p>
  );
}

/**
 * Step 1, scheda B1: form del prodotto, anteprima, esempi e salvataggio automatico.
 * I campi hanno anche `defaultValue`, così l'HTML del server mostra i valori prima che parta JavaScript.
 */
export function StepProdotto({ testId, iniziali, immagineUrl, salva, avanza }: StepProdottoProps) {
  const {
    register,
    control,
    handleSubmit,
    reset,
    formState: { errors },
  } = useForm<ValoriScheda>({
    defaultValues: iniziali,
    mode: "onTouched",
    resolver: resolverScheda(immagineUrl),
  });
  // Con defaultValues completi, useWatch restituisce sempre tutti i campi.
  const valori = useWatch({ control }) as ValoriScheda;
  const chiave = chiaveBozza(testId ?? "nuovo");

  const ultimoSalvato = useRef<ProdottoInput | null>(prodottoValido(iniziali, immagineUrl));
  // I valori del form adesso: servono a fine salvataggio, quando `valori` può essere già vecchio.
  const valoriAttuali = useRef<ValoriScheda>(valori);
  // Conta i salvataggi partiti: solo l'ultimo aggiorna stato e bozza.
  const ultimaRichiesta = useRef(0);
  const [stato, setStato] = useState<StatoSalvataggio>({ tipo: "salvato" });
  const [erroreAvanti, setErroreAvanti] = useState<string | null>(null);
  const [inviando, avvia] = useTransition();

  // Riprende la bozza di questo browser, se è diversa dalla scheda salvata.
  useEffect(() => {
    const bozza = leggiBozza(window.localStorage.getItem(chiave));
    if (bozza !== null && !stessiValori(bozza, iniziali)) {
      reset(bozza, { keepDefaultValues: true });
    }
  }, [chiave, iniziali, reset]);

  // A ogni modifica: bozza nel browser, poi salvataggio sull'API se la scheda è valida.
  useEffect(() => {
    valoriAttuali.current = valori;
    window.localStorage.setItem(chiave, scriviBozza(valori));
    if (!salva) return;

    const prossimo = statoDopoModifica(valori, ultimoSalvato.current, immagineUrl);
    setStato(prossimo);
    if (prossimo.tipo !== "da-salvare") return;

    const timer = window.setTimeout(async () => {
      const richiesta = ++ultimaRichiesta.current;
      setStato({ tipo: "in-corso" });
      const esito = await salva(prossimo.prodotto);
      // Un salvataggio partito dopo questo ha già il suo esito, più recente.
      if (richiesta !== ultimaRichiesta.current) return;
      if (!esito.salvato) {
        setStato({ tipo: "errore", messaggio: esito.messaggio });
        return;
      }
      ultimoSalvato.current = prossimo.prodotto;
      // Se l'utente ha modificato il form durante il salvataggio, la bozza resta.
      const dopo = statoDopoSalvataggio(valoriAttuali.current, prossimo.prodotto, immagineUrl);
      if (dopo.cancellaBozza) window.localStorage.removeItem(chiave);
      setStato(dopo.stato);
    }, ATTESA_SALVATAGGIO_MS);
    return () => window.clearTimeout(timer);
  }, [valori, chiave, salva, immagineUrl]);

  function usaEsempio(esempio: ValoriScheda) {
    if (haTesto(valori) && !window.confirm("Vuoi sostituire quello che hai scritto con l'esempio?")) {
      return;
    }
    reset(esempio, { keepDefaultValues: true });
  }

  const invia = handleSubmit((dati) => {
    const esito = verificaScheda(dati, immagineUrl);
    if (!esito.valida) return;
    setErroreAvanti(null);
    // Se Avanti riesce, la server action cambia pagina e il codice dopo `await` non gira:
    // la bozza si cancella prima e si riscrive solo se il salvataggio non va a buon fine.
    window.localStorage.removeItem(chiave);
    avvia(async () => {
      const risultato = await avanza(esito.prodotto);
      if (!risultato.salvato) {
        window.localStorage.setItem(chiave, scriviBozza(dati));
        setErroreAvanti(risultato.messaggio);
      }
    });
  });

  const descrittoreErrore = (campo: CampoScheda) =>
    errors[campo] ? `errore-${campo}` : undefined;

  return (
    <>
      <Pannello titolo="La scheda del prodotto">
        <form id={ID_FORM_PRODOTTO} onSubmit={invia} noValidate className="grid gap-5">
          <div className="flex flex-wrap items-center gap-2 text-sm">
            <span className="text-inchiostro-tenue">Non sai da dove partire?</span>
            {ESEMPI.map((esempio) => (
              <button
                key={esempio.titolo}
                type="button"
                onClick={() => usaEsempio(esempio.valori)}
                className="rounded-full border border-dashed border-input px-3 py-1 hover:bg-muted"
              >
                {esempio.titolo}
              </button>
            ))}
          </div>
          <p className="-mt-3 text-xs text-inchiostro-tenue">
            Gli esempi sono prodotti inventati, solo per mostrare come compilare la scheda.
          </p>

          <div className="grid gap-2">
            <Label htmlFor="nome">Nome del prodotto</Label>
            <Input
              id="nome"
              autoComplete="off"
              aria-invalid={errors.nome ? true : undefined}
              aria-describedby={descrittoreErrore("nome")}
              defaultValue={iniziali.nome}
              {...register("nome")}
            />
            <Errore id="errore-nome" messaggio={errors.nome?.message} />
          </div>

          <fieldset className="grid gap-2" aria-describedby={descrittoreErrore("categoria")}>
            <legend className="mb-2 text-sm font-medium">Categoria</legend>
            <div className="flex flex-wrap gap-2">
              {CATEGORIE.map((c) => (
                <label
                  key={c.valore}
                  className="cursor-pointer rounded-full has-[:focus-visible]:ring-3 has-[:focus-visible]:ring-ring/50"
                >
                  <input
                    type="radio"
                    value={c.valore}
                    className="sr-only"
                    defaultChecked={iniziali.categoria === c.valore}
                    {...register("categoria")}
                  />
                  <Chip selezionato={valori.categoria === c.valore}>{c.etichetta}</Chip>
                </label>
              ))}
            </div>
            <Errore id="errore-categoria" messaggio={errors.categoria?.message} />
          </fieldset>

          <div className="grid gap-2">
            <Label htmlFor="descrizione">Descrizione</Label>
            <textarea
              id="descrizione"
              className={CLASSI_TEXTAREA}
              placeholder="Cos'è, a cosa serve, cosa lo rende diverso."
              aria-invalid={errors.descrizione ? true : undefined}
              aria-describedby={descrittoreErrore("descrizione")}
              defaultValue={iniziali.descrizione}
              {...register("descrizione")}
            />
            <Errore id="errore-descrizione" messaggio={errors.descrizione?.message} />
          </div>

          <div className="grid gap-2">
            <Label htmlFor="confezione">Confezione</Label>
            <Input
              id="confezione"
              placeholder="Per esempio: vasetto di vetro da 200 g"
              aria-invalid={errors.confezione ? true : undefined}
              aria-describedby={descrittoreErrore("confezione")}
              defaultValue={iniziali.confezione}
              {...register("confezione")}
            />
            <Errore id="errore-confezione" messaggio={errors.confezione?.message} />
          </div>

          <div className="grid gap-2 sm:max-w-48">
            <Label htmlFor="prezzo">Prezzo indicativo (€, IVA inclusa)</Label>
            <Input
              id="prezzo"
              inputMode="decimal"
              placeholder="14,90"
              aria-invalid={errors.prezzo ? true : undefined}
              aria-describedby={["aiuto-prezzo", descrittoreErrore("prezzo")].filter(Boolean).join(" ")}
              defaultValue={iniziali.prezzo}
              {...register("prezzo")}
            />
            <p id="aiuto-prezzo" className="text-xs text-inchiostro-tenue">
              È il punto di partenza: allo step 3 proviamo anche altri prezzi.
            </p>
            <Errore id="errore-prezzo" messaggio={errors.prezzo?.message} />
          </div>

          <div className="grid gap-2">
            <Label htmlFor="canale_vendita">Dove lo venderai</Label>
            <Input
              id="canale_vendita"
              placeholder="Per esempio: negozio online, farmacie, supermercati"
              aria-invalid={errors.canale_vendita ? true : undefined}
              aria-describedby={descrittoreErrore("canale_vendita")}
              defaultValue={iniziali.canale_vendita}
              {...register("canale_vendita")}
            />
            <Errore id="errore-canale_vendita" messaggio={errors.canale_vendita?.message} />
          </div>

          <div aria-live="polite" className="grid gap-1 text-sm">
            <p
              className={cn(
                stato.tipo === "errore" ? "font-semibold text-destructive" : "text-inchiostro-tenue",
              )}
            >
              {inviando ? "Salvataggio in corso…" : testoStato(stato, salva === undefined)}
            </p>
            {erroreAvanti && (
              <p role="alert" className="font-semibold text-destructive">
                {erroreAvanti}
              </p>
            )}
          </div>
        </form>
      </Pannello>
      <AnteprimaProdotto valori={{ ...VALORI_VUOTI, ...valori }} />
    </>
  );
}
