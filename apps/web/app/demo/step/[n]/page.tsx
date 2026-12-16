import type { ComponentType } from "react";
import { notFound } from "next/navigation";
import { IntestazioneStep } from "@/components/campione/intestazione-step";
import { Stepper } from "@/components/campione/stepper";
import { NavigazioneDemo } from "@/components/demo/navigazione-demo";
import { StepCompreresti } from "@/components/demo/step-compreresti";
import { StepMargini } from "@/components/demo/step-margini";
import { StepPricing } from "@/components/demo/step-pricing";
import { StepProdotto } from "@/components/demo/step-prodotto";
import { StepReview } from "@/components/demo/step-review";
import { StepTarget } from "@/components/demo/step-target";
import { risposte, target } from "@/lib/demo/dati-finti";
import {
  STEP_DEMO,
  leggiStepDemo,
  linkStepDemo,
  stepDemoFatti,
  type StepDemo,
} from "@/lib/demo/step-demo";
import { formattaEuro } from "@/lib/formato";

interface PaginaDemo {
  titolo?: string;
  descrizione: string;
  Contenuto: ComponentType;
}

const PAGINE: Record<StepDemo, PaginaDemo> = {
  1: {
    titolo: "Descrivi il prodotto che vuoi testare",
    descrizione: `Campione fa valutare il tuo prodotto a ${target.clientiSimulati} clienti simulati italiani prima che tu lo produca: scopri se piace, a che prezzo e quanto ci guadagni. Non servono dati di vendita, basta la scheda del prodotto.`,
    Contenuto: StepProdotto,
  },
  2: {
    descrizione:
      "Scegli le persone a cui vuoi vendere. Campione prepara i clienti simulati con queste caratteristiche.",
    Contenuto: StepTarget,
  },
  3: {
    descrizione:
      "I clienti simulati vedono il prodotto a prezzi diversi e dicono se lo comprerebbero. Così trovi la fascia di prezzo che convince di più.",
    Contenuto: StepPricing,
  },
  4: {
    titolo: `Lo compreresti a ${formattaEuro(risposte.prezzo)}?`,
    descrizione:
      "I clienti simulati leggono la scheda, rispondono sì, forse o no e spiegano perché. Ogni percentuale ha il suo margine d'errore.",
    Contenuto: StepCompreresti,
  },
  5: {
    descrizione:
      "Inserisci i costi e guarda quanto guadagni a ogni pezzo e quanti pezzi devi vendere per rientrare delle spese.",
    Contenuto: StepMargini,
  },
  7: {
    descrizione:
      "Rivedi i risultati, prova a cambiare prezzo, target o confezione e confronta gli scenari prima di decidere.",
    Contenuto: StepReview,
  },
};

export function generateStaticParams() {
  return STEP_DEMO.map((n) => ({ n: String(n) }));
}

export default async function PaginaStepDemo({
  params,
}: {
  params: Promise<{ n: string }>;
}) {
  const step = leggiStepDemo((await params).n);
  if (step === null) notFound();

  const { titolo, descrizione, Contenuto } = PAGINE[step];
  return (
    <main className="mx-auto w-full max-w-6xl px-bordo py-sezione md:px-8">
      <Stepper stepCorrente={step} completati={stepDemoFatti(step)} link={linkStepDemo()} />
      <div className="mt-sezione grid gap-sezione lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]">
        <IntestazioneStep numero={step} titolo={titolo} descrizione={descrizione} />
        <div className="flex min-w-0 flex-col gap-6">
          <Contenuto />
        </div>
      </div>
      <NavigazioneDemo step={step} />
    </main>
  );
}
