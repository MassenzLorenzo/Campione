import { Suspense } from "react";
import { notFound, redirect } from "next/navigation";
import { IntestazioneStep } from "@/components/campione/intestazione-step";
import { Stepper } from "@/components/campione/stepper";
import { Caricamento } from "@/components/percorso/caricamento";
import { ErroreApi } from "@/components/percorso/errore-api";
import { NavigazioneStep } from "@/components/percorso/navigazione-step";
import { SchermataInArrivo } from "@/components/percorso/schermata-in-arrivo";
import { ContenutoTarget } from "@/components/target/contenuto-target";
import { leggiTest } from "@/lib/api/test";
import {
  DESCRIZIONE_STEP,
  indirizzoStep,
  leggiNumeroStep,
  linkStep,
  stepApribile,
  stepFatti,
  stepRaggiunto,
} from "@/lib/navigazione";
import { vaiAvanti } from "./azioni";

interface Parametri {
  params: Promise<{ id: string; n: string }>;
  searchParams: Promise<{ errore?: string }>;
}

async function Step({ params, searchParams }: Parametri) {
  const { id, n } = await params;
  const numero = leggiNumeroStep(n);
  if (numero === null) notFound();

  const risultato = await leggiTest(id);
  if (risultato.esito === "non-trovato") notFound();
  if (risultato.esito === "errore") return <ErroreApi messaggio={risultato.messaggio} />;

  const raggiunto = stepRaggiunto(risultato.test.step_corrente);
  if (!stepApribile(numero, raggiunto)) redirect(indirizzoStep(id, raggiunto));

  const { errore } = await searchParams;
  return (
    <main className="mx-auto w-full max-w-6xl px-bordo py-sezione md:px-8">
      <Stepper
        stepCorrente={numero}
        completati={stepFatti(raggiunto)}
        link={linkStep(id, raggiunto)}
      />
      <div className="mt-sezione grid gap-sezione lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]">
        <IntestazioneStep numero={numero} descrizione={DESCRIZIONE_STEP[numero]} />
        <div className="flex min-w-0 flex-col gap-6">
          {numero === 2 ? (
            <ContenutoTarget testId={id} />
          ) : (
            <SchermataInArrivo numero={numero} />
          )}
        </div>
      </div>
      <NavigazioneStep
        testId={id}
        numero={numero}
        avanti={vaiAvanti.bind(null, id, numero)}
        erroreSalvataggio={errore === "salvataggio"}
      />
    </main>
  );
}

/** Uno step di un test: Stepper, contenuto dello step, Indietro e Avanti. */
export default function PaginaStep(props: Parametri) {
  return (
    <Suspense fallback={<Caricamento />}>
      <Step {...props} />
    </Suspense>
  );
}
