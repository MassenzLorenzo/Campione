import { Suspense } from "react";
import { notFound, redirect } from "next/navigation";
import { IntestazioneStep } from "@/components/campione/intestazione-step";
import { Stepper } from "@/components/campione/stepper";
import { Caricamento } from "@/components/percorso/caricamento";
import { ErroreApi } from "@/components/percorso/errore-api";
import { NavigazioneStep } from "@/components/percorso/navigazione-step";
import { SchermataInArrivo } from "@/components/percorso/schermata-in-arrivo";
import { ID_FORM_PRODOTTO, StepProdotto } from "@/components/percorso/step-prodotto";
import { ContenutoTarget } from "@/components/target/contenuto-target";
import { leggiTest } from "@/lib/api/test";
import type { Test } from "@/lib/api/tipi";
import {
  DESCRIZIONE_STEP,
  indirizzoStep,
  leggiNumeroStep,
  linkStep,
  stepApribile,
  stepFatti,
  stepRaggiunto,
} from "@/lib/navigazione";
import type { NumeroStep } from "@/lib/percorso";
import { valoriDaProdotto } from "@/lib/prodotto/scheda";
import { salvaProdotto, salvaProdottoEAvanza, vaiAvanti } from "./azioni";

/** Il contenuto dello step: la schermata vera, se c'è già, o il segnaposto. */
function ContenutoStep({ test, numero }: { test: Test; numero: NumeroStep }) {
  if (numero === 1) {
    return (
      <StepProdotto
        testId={test.id}
        iniziali={valoriDaProdotto(test.prodotto)}
        immagineUrl={test.prodotto.immagine_url ?? null}
        salva={salvaProdotto.bind(null, test.id)}
        avanza={salvaProdottoEAvanza.bind(null, test.id)}
      />
    );
  }
  if (numero === 2) return <ContenutoTarget testId={test.id} />;
  return <SchermataInArrivo numero={numero} />;
}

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
          <ContenutoStep test={risultato.test} numero={numero} />
        </div>
      </div>
      <NavigazioneStep
        testId={id}
        numero={numero}
        avanti={
          numero === 1 ? { modulo: ID_FORM_PRODOTTO } : { azione: vaiAvanti.bind(null, id, numero) }
        }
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
