import { ArrowLeft, ArrowRight } from "lucide-react";
import { LinkBottone } from "@/components/campione/link-bottone";
import { indirizzoStepDemo, stepDemoVicini, type StepDemo } from "@/lib/demo/step-demo";
import { trovaStep } from "@/lib/percorso";

/** Indietro e Avanti tra le pagine della demo. */
export function NavigazioneDemo({ step }: { step: StepDemo }) {
  const { precedente, successivo } = stepDemoVicini(step);
  const saltaStep = successivo !== null && successivo - step > 1;

  return (
    <nav
      aria-label="Step della demo"
      className="mt-sezione flex flex-col gap-3 border-t pt-6"
    >
      {saltaStep && (
        <p className="text-sm text-inchiostro-tenue">
          Lo step 6 &quot;Persone vere&quot; nel prototipo si fa a mano: la demo lo salta.
        </p>
      )}
      <div className="flex flex-wrap items-center justify-between gap-3">
        {precedente ? (
          <LinkBottone href={indirizzoStepDemo(precedente)} variante="outline">
            <ArrowLeft aria-hidden />
            Indietro
          </LinkBottone>
        ) : (
          <span />
        )}
        {successivo ? (
          <LinkBottone href={indirizzoStepDemo(successivo)}>
            Avanti: {trovaStep(successivo).titolo}
            <ArrowRight aria-hidden />
          </LinkBottone>
        ) : (
          <LinkBottone href={indirizzoStepDemo(1)}>Ricomincia la demo</LinkBottone>
        )}
      </div>
    </nav>
  );
}
