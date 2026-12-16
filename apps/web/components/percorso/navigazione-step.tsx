import { ArrowLeft, ArrowRight } from "lucide-react";
import { LinkBottone } from "@/components/campione/link-bottone";
import { buttonVariants } from "@/components/ui/button";
import { indirizzoStep, stepVicini } from "@/lib/navigazione";
import { trovaStep, type NumeroStep } from "@/lib/percorso";
import { cn } from "@/lib/utils";

/**
 * Cosa fa Avanti:
 * - `azione`: la server action che salva lo step successivo e lo apre;
 * - `modulo`: invia il form dello step con questo id, che salva i dati e poi va avanti.
 */
export type Avanti = { azione: () => Promise<void> } | { modulo: string };

export interface NavigazioneStepProps {
  /** null: il test non esiste ancora (step 1 di un test nuovo). */
  testId: string | null;
  numero: NumeroStep;
  avanti: Avanti;
  erroreSalvataggio: boolean;
}

/** Indietro e Avanti tra gli step di un test. Avanti salva sul server. */
export function NavigazioneStep({
  testId,
  numero,
  avanti,
  erroreSalvataggio,
}: NavigazioneStepProps) {
  const { precedente, successivo } = stepVicini(numero);
  const classiAvanti = cn(buttonVariants(), "h-10 px-4");

  return (
    <nav aria-label="Step del test" className="mt-sezione flex flex-col gap-3 border-t pt-6">
      {erroreSalvataggio && (
        <p role="alert" className="text-sm font-semibold text-destructive">
          Non siamo riusciti a salvare il passaggio allo step successivo. Riprova tra poco.
        </p>
      )}
      <div className="flex flex-wrap items-center justify-between gap-3">
        {precedente && testId !== null ? (
          <LinkBottone href={indirizzoStep(testId, precedente)} variante="outline">
            <ArrowLeft aria-hidden />
            Indietro
          </LinkBottone>
        ) : (
          <span />
        )}
        {successivo === null && (
          <p className="text-sm text-inchiostro-tenue">Sei all&apos;ultimo step del percorso.</p>
        )}
        {successivo !== null && "modulo" in avanti && (
          <button type="submit" form={avanti.modulo} className={classiAvanti}>
            Avanti: {trovaStep(successivo).titolo}
            <ArrowRight aria-hidden />
          </button>
        )}
        {successivo !== null && "azione" in avanti && (
          <form action={avanti.azione}>
            <button type="submit" className={classiAvanti}>
              Avanti: {trovaStep(successivo).titolo}
              <ArrowRight aria-hidden />
            </button>
          </form>
        )}
      </div>
    </nav>
  );
}
