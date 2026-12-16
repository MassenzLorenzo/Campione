import { TriangleExclamationPoint } from "lucide-react";
import { cn } from "@/lib/utils";

/**
 * I limiti dei clienti simulati (regola 6 di CLAUDE.md): sono più ottimisti
 * delle persone vere ed esagerano le differenze tra segmenti.
 */
export type ArgomentoAvviso = "ottimismo" | "segmenti";

const TESTI: Record<ArgomentoAvviso, { titolo: string; testo: string }> = {
  ottimismo: {
    titolo: "I clienti simulati sono più ottimisti delle persone vere",
    testo:
      "Dicono sì più spesso di quanto farebbero davvero. Usa queste percentuali per confrontare idee e prezzi, non come vendite sicure.",
  },
  segmenti: {
    titolo: "Le differenze tra gruppi sono esagerate",
    testo:
      "I clienti simulati ingrandiscono le differenze tra fasce d'età e zone. Verificale con persone vere prima di decidere.",
  },
};

export interface AvvisoSimulatiProps {
  argomento: ArgomentoAvviso;
  className?: string;
}

export function AvvisoSimulati({ argomento, className }: AvvisoSimulatiProps) {
  const { titolo, testo } = TESTI[argomento];
  return (
    <aside
      className={cn(
        "flex gap-3 rounded-xl border border-arancio/30 bg-arancio/5 p-4 text-sm",
        className,
      )}
    >
      <TriangleExclamationPoint aria-hidden className="mt-0.5 size-4 shrink-0 text-arancio" />
      <div>
        <p className="font-semibold text-arancio">{titolo}</p>
        <p className="mt-1">{testo}</p>
      </div>
    </aside>
  );
}
