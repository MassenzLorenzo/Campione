import type { Metadata } from "next";
import { IntestazioneStep } from "@/components/campione/intestazione-step";
import { Stepper } from "@/components/campione/stepper";
import { NavigazioneStep } from "@/components/percorso/navigazione-step";
import { ID_FORM_PRODOTTO, StepProdotto } from "@/components/percorso/step-prodotto";
import { DESCRIZIONE_STEP } from "@/lib/navigazione";
import { VALORI_VUOTI } from "@/lib/prodotto/scheda";
import { creaTestEAvanza } from "./azioni";

export const metadata: Metadata = { title: "Nuovo test · Campione" };

/**
 * /test/nuovo: lo step 1 di un test che non esiste ancora. Il test si crea con Avanti.
 * Finché non c'è la dashboard (APP-01, #11) è l'unico modo di iniziare un test dall'app.
 */
export default function PaginaNuovoTest() {
  return (
    <main className="mx-auto w-full max-w-6xl px-bordo py-sezione md:px-8">
      <Stepper stepCorrente={1} completati={[]} link={{}} />
      <div className="mt-sezione grid gap-sezione lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]">
        <IntestazioneStep numero={1} descrizione={DESCRIZIONE_STEP[1]} />
        <div className="flex min-w-0 flex-col gap-6">
          <StepProdotto
            testId={null}
            iniziali={VALORI_VUOTI}
            immagineUrl={null}
            avanza={creaTestEAvanza}
          />
        </div>
      </div>
      <NavigazioneStep
        testId={null}
        numero={1}
        avanti={{ modulo: ID_FORM_PRODOTTO }}
        erroreSalvataggio={false}
      />
    </main>
  );
}
