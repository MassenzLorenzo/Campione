"use client";

import { useRef, useState, useTransition } from "react";
import { Chip } from "@/components/campione/chip";
import { Pannello } from "@/components/campione/pannello";
import { Distribuzione } from "@/components/target/distribuzione";
import { Button } from "@/components/ui/button";
import type { EsitoTarget } from "@/lib/api/target";
import type { Target, TargetInput } from "@/lib/api/tipi";
import {
  GRUPPO_AREA,
  GRUPPO_ETA,
  GRUPPO_REDDITO,
  GRUPPO_SESSO,
  TARGET_ITALIA,
  cambiaOpzione,
  eTuttaItalia,
  gruppiConPochiProfili,
  personeInParole,
  quotaInParole,
  sceltaDelTarget,
  type GruppoOpzioni,
} from "@/lib/target";

const MESSAGGIO_NON_SALVATO =
  "Non siamo riusciti a salvare il target: il riepilogo mostra l'ultima scelta salvata.";

interface SelettoreProps<V> {
  gruppo: GruppoOpzioni<V>;
  scelte: readonly V[];
  onCambia: (scelte: V[]) => void;
}

function Opzione({
  scelta,
  onPremi,
  children,
}: {
  scelta: boolean;
  onPremi: () => void;
  children: string;
}) {
  return (
    <button
      type="button"
      aria-pressed={scelta}
      onClick={onPremi}
      className="rounded-full outline-none focus-visible:ring-3 focus-visible:ring-ring/50"
    >
      <Chip selezionato={scelta}>{children}</Chip>
    </button>
  );
}

function Selettore<V>({ gruppo, scelte, onCambia }: SelettoreProps<V>) {
  const id = `target-${gruppo.criterio}`;
  const tutte = gruppo.opzioni.map((o) => o.valore);
  return (
    <div className="grid gap-2">
      <p id={id} className="text-sm font-medium">
        {gruppo.titolo}
      </p>
      <div role="group" aria-labelledby={id} className="flex flex-wrap gap-2">
        <Opzione scelta={scelte.length === 0} onPremi={() => onCambia([])}>
          Tutti
        </Opzione>
        {gruppo.opzioni.map((o) => (
          <Opzione
            key={String(o.valore)}
            scelta={scelte.includes(o.valore)}
            onPremi={() => onCambia(cambiaOpzione(scelte, o.valore, tutte))}
          >
            {o.etichetta}
          </Opzione>
        ))}
      </div>
      {gruppo.aiuto && <p className="text-xs text-inchiostro-tenue">{gruppo.aiuto}</p>}
    </div>
  );
}

function Riepilogo({ target, inAggiornamento }: { target: Target; inAggiornamento: boolean }) {
  const pochi = gruppiConPochiProfili(target);
  return (
    <Pannello titolo={`${target.profili_totali} clienti simulati pronti`}>
      <p aria-live="polite" className="text-sm">
        {inAggiornamento ? (
          "Aggiorno il riepilogo…"
        ) : (
          <>
            Italiani di 18–79 anni nel tuo target:{" "}
            <strong>{quotaInParole(target.quota_italiani)}</strong>, circa{" "}
            <strong>{personeInParole(target.persone)}</strong> secondo l&apos;Istat. I clienti
            simulati sono sempre{" "}
            {target.profili_totali}, distribuiti come queste persone.
          </>
        )}
      </p>
      <div className="mt-5 grid gap-5">
        <Distribuzione titolo="Per età" gruppi={target.per_eta} />
        <Distribuzione titolo="Per zona" gruppi={target.per_area} />
      </div>
      {pochi.length > 0 && (
        <p className="mt-5 text-sm text-inchiostro-tenue">
          Pochi clienti simulati in:{" "}
          {pochi.map((g) => `${g.etichetta} (${g.profili})`).join(", ")}. I risultati di questi
          gruppi avranno affidabilità bassa: prendili come un&apos;indicazione.
        </p>
      )}
    </Pannello>
  );
}

export interface StepTargetProps {
  iniziale: Target;
  /** La server action che salva il target sull'API e restituisce il nuovo riepilogo. */
  salva: (scelta: TargetInput) => Promise<EsitoTarget>;
}

/**
 * Step 2, scheda B2. Ogni scelta si salva subito, così Avanti non perde niente.
 * I salvataggi vanno in fila e si mostra solo la risposta all'ultima scelta.
 */
export function StepTarget({ iniziale, salva }: StepTargetProps) {
  const [scelta, setScelta] = useState<TargetInput>(() => sceltaDelTarget(iniziale));
  const [riepilogo, setRiepilogo] = useState<Target>(iniziale);
  const [errore, setErrore] = useState(false);
  const [inAggiornamento, startTransition] = useTransition();
  const coda = useRef<Promise<unknown>>(Promise.resolve());
  const ultima = useRef(0);

  function salvaScelta(nuova: TargetInput) {
    setScelta(nuova);
    const numero = ++ultima.current;
    const salvataggio = coda.current.then(() => salva(nuova));
    coda.current = salvataggio.catch(() => undefined);
    startTransition(async () => {
      const esito = await salvataggio.catch(() => null);
      if (numero !== ultima.current) return;
      if (esito?.esito === "ok") {
        setRiepilogo(esito.dati);
        setErrore(false);
      } else {
        setErrore(true);
      }
    });
  }

  return (
    <>
      <Pannello titolo="A chi vuoi venderlo?">
        <div className="grid gap-5">
          <Selettore
            gruppo={GRUPPO_ETA}
            scelte={scelta.fasce_eta}
            onCambia={(v) => salvaScelta({ ...scelta, fasce_eta: v })}
          />
          <Selettore
            gruppo={GRUPPO_SESSO}
            scelte={scelta.sessi}
            onCambia={(v) => salvaScelta({ ...scelta, sessi: v })}
          />
          <Selettore
            gruppo={GRUPPO_AREA}
            scelte={scelta.ripartizioni}
            onCambia={(v) => salvaScelta({ ...scelta, ripartizioni: v })}
          />
          <Selettore
            gruppo={GRUPPO_REDDITO}
            scelte={scelta.quinti_reddito}
            onCambia={(v) => salvaScelta({ ...scelta, quinti_reddito: v })}
          />
          <div className="flex flex-wrap items-center justify-between gap-3">
            <p className="text-sm text-inchiostro-tenue">
              {eTuttaItalia(scelta)
                ? "Stai usando tutta la popolazione italiana di 18–79 anni."
                : "Non sai chi scegliere? Torna a tutta Italia."}
            </p>
            {!eTuttaItalia(scelta) && (
              <Button variant="outline" onClick={() => salvaScelta(TARGET_ITALIA)}>
                Tutta Italia
              </Button>
            )}
          </div>
          {errore && (
            <div role="alert" className="flex flex-wrap items-center gap-3">
              <p className="text-sm font-semibold text-destructive">{MESSAGGIO_NON_SALVATO}</p>
              <Button variant="outline" onClick={() => salvaScelta(scelta)}>
                Riprova
              </Button>
            </div>
          )}
        </div>
      </Pannello>
      <Riepilogo target={riepilogo} inAggiornamento={inAggiornamento} />
    </>
  );
}
