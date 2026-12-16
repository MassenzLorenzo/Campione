import { cn } from "@/lib/utils";
import { contatoreStep, nomeFase, trovaStep, type NumeroStep } from "@/lib/percorso";
import { TESTO_FASE } from "./colori-fase";

export interface IntestazioneStepProps {
  numero: NumeroStep;
  descrizione: string;
  /** Sostituisce il titolo standard dello step. */
  titolo?: string;
  className?: string;
}

/** Contatore "01 / 08", fase, titolo e descrizione: l'apertura di ogni step. */
export function IntestazioneStep({
  numero,
  descrizione,
  titolo,
  className,
}: IntestazioneStepProps) {
  const step = trovaStep(numero);
  return (
    <header className={className}>
      <p className="font-titolo text-sm font-semibold text-arancio">
        {contatoreStep(numero)}
      </p>
      <p
        className={cn(
          "mt-2 text-xs font-semibold tracking-wide uppercase",
          TESTO_FASE[step.fase],
        )}
      >
        {nomeFase(step.fase)}
      </p>
      <h1 className="mt-1 text-titolo-pagina font-semibold">{titolo ?? step.titolo}</h1>
      <p className="mt-3 max-w-prose text-inchiostro-tenue">{descrizione}</p>
    </header>
  );
}
