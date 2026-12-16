import Link from "next/link";
import { Check } from "lucide-react";
import { cn } from "@/lib/utils";
import {
  FASI,
  stepDellaFase,
  type Fase,
  type NumeroStep,
  type Step,
} from "@/lib/percorso";
import { BORDO_FASE, SFONDO_FASE, TESTO_FASE } from "./colori-fase";

export interface StepperProps {
  stepCorrente: NumeroStep;
  /** Step già fatti. Se manca, sono fatti tutti quelli prima dello step corrente. */
  completati?: readonly NumeroStep[];
  /** Indirizzo degli step raggiungibili. Uno step senza indirizzo non è cliccabile. */
  link?: Partial<Record<NumeroStep, string>>;
  className?: string;
}

type StatoStep = "fatto" | "corrente" | "da-fare";

function statoStep(
  numero: NumeroStep,
  corrente: NumeroStep,
  completati: readonly NumeroStep[] | undefined,
): StatoStep {
  if (numero === corrente) return "corrente";
  const fatto = completati ? completati.includes(numero) : numero < corrente;
  return fatto ? "fatto" : "da-fare";
}

const TESTO_STATO: Record<StatoStep, string> = {
  fatto: "fatto",
  corrente: "step attuale",
  "da-fare": "da fare",
};

function Pallino({ step, stato }: { step: Step; stato: StatoStep }) {
  return (
    <span
      aria-hidden
      className={cn(
        "flex size-6 shrink-0 items-center justify-center rounded-full border text-xs font-semibold",
        stato === "fatto" && [SFONDO_FASE[step.fase], BORDO_FASE[step.fase], "text-carta"],
        stato === "corrente" && "border-inchiostro bg-inchiostro text-carta",
        stato === "da-fare" && "border-input bg-carta text-inchiostro-tenue",
      )}
    >
      {stato === "fatto" ? <Check className="size-3.5" strokeWidth={3} /> : step.numero}
    </span>
  );
}

function VoceStep({
  step,
  stato,
  href,
}: {
  step: Step;
  stato: StatoStep;
  href?: string;
}) {
  const contenuto = (
    <>
      <Pallino step={step} stato={stato} />
      <span className="flex flex-col">
        <span
          className={cn(
            "text-sm leading-tight",
            stato === "corrente" ? "font-semibold text-inchiostro" : "text-inchiostro-tenue",
          )}
        >
          {step.titolo}
          <span className="sr-only"> ({TESTO_STATO[stato]})</span>
        </span>
        {step.manuale && (
          <span className="text-xs text-inchiostro-tenue">manuale nel prototipo</span>
        )}
      </span>
    </>
  );

  const classi = "flex items-start gap-2 rounded-md py-0.5";
  return (
    <li aria-current={stato === "corrente" ? "step" : undefined}>
      {href && stato !== "corrente" ? (
        <Link href={href} className={cn(classi, "hover:underline")}>
          {contenuto}
        </Link>
      ) : (
        <div className={classi}>{contenuto}</div>
      )}
    </li>
  );
}

function ColonnaFase({
  fase,
  nome,
  stepCorrente,
  completati,
  link,
}: {
  fase: Fase;
  nome: string;
  stepCorrente: NumeroStep;
  completati: readonly NumeroStep[] | undefined;
  link: Partial<Record<NumeroStep, string>>;
}) {
  const steps = stepDellaFase(fase);
  const iniziata = steps[0].numero <= stepCorrente;
  return (
    <li>
      <div
        aria-hidden
        className={cn("h-1 rounded-full", SFONDO_FASE[fase], !iniziata && "opacity-25")}
      />
      <p
        className={cn(
          "mt-2 text-xs font-semibold tracking-wide uppercase",
          TESTO_FASE[fase],
        )}
      >
        {nome}
      </p>
      <ol className="mt-1.5 space-y-1.5">
        {steps.map((step) => (
          <VoceStep
            key={step.numero}
            step={step}
            stato={statoStep(step.numero, stepCorrente, completati)}
            href={link[step.numero]}
          />
        ))}
      </ol>
    </li>
  );
}

/** Il percorso in 8 step diviso nelle 4 fasi Prepara, Simula, Verifica, Decidi. */
export function Stepper({
  stepCorrente,
  completati,
  link = {},
  className,
}: StepperProps) {
  return (
    <nav aria-label="Percorso del test" className={className}>
      <ol className="grid grid-cols-2 gap-x-4 gap-y-5 md:grid-cols-4">
        {FASI.map((fase) => (
          <ColonnaFase
            key={fase.id}
            fase={fase.id}
            nome={fase.nome}
            stepCorrente={stepCorrente}
            completati={completati}
            link={link}
          />
        ))}
      </ol>
    </nav>
  );
}
