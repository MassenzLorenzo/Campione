import { ArrowLeft, ArrowRight } from "lucide-react";
import { LinkBottone } from "@/components/campione/link-bottone";
import { buttonVariants } from "@/components/ui/button";
import { indirizzoStep, stepVicini } from "@/lib/navigazione";
import { trovaStep, type NumeroStep } from "@/lib/percorso";
import { cn } from "@/lib/utils";

export interface NavigazioneStepProps {
  testId: string;
  numero: NumeroStep;
  /** La server action che salva lo step successivo e lo apre. */
  avanti: () => Promise<void>;
  erroreSalvataggio: boolean;
}

/** Indietro e Avanti tra gli step di un test. Avanti salva lo step sul server. */
export function NavigazioneStep({
  testId,
  numero,
  avanti,
  erroreSalvataggio,
}: NavigazioneStepProps) {
  const { precedente, successivo } = stepVicini(numero);

  return (
    <nav aria-label="Step del test" className="mt-sezione flex flex-col gap-3 border-t pt-6">
      {erroreSalvataggio && (
        <p role="alert" className="text-sm font-semibold text-destructive">
          Non siamo riusciti a salvare il passaggio allo step successivo. Riprova tra poco.
        </p>
      )}
      <div className="flex flex-wrap items-center justify-between gap-3">
        {precedente ? (
          <LinkBottone href={indirizzoStep(testId, precedente)} variante="outline">
            <ArrowLeft aria-hidden />
            Indietro
          </LinkBottone>
        ) : (
          <span />
        )}
        {successivo ? (
          <form action={avanti}>
            <button type="submit" className={cn(buttonVariants(), "h-10 px-4")}>
              Avanti: {trovaStep(successivo).titolo}
              <ArrowRight aria-hidden />
            </button>
          </form>
        ) : (
          <p className="text-sm text-inchiostro-tenue">Sei all&apos;ultimo step del percorso.</p>
        )}
      </div>
    </nav>
  );
}
