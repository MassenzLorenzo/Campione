import { cn } from "@/lib/utils";
import {
  TACCHE_TOTALI,
  nomeLivello,
  spiegazioneLivello,
  tacchePiene,
  type Affidabilita,
  type LivelloAffidabilita,
} from "@/lib/affidabilita";

export interface BadgeAffidabilitaProps extends Affidabilita {
  /** Mostra sotto il badge una frase che spiega cosa vuol dire il livello. */
  mostraSpiegazione?: boolean;
  className?: string;
}

const COLORI: Record<LivelloAffidabilita, { badge: string; pieno: string }> = {
  alta: {
    badge: "border-affidabilita-alta/40 text-affidabilita-alta",
    pieno: "bg-affidabilita-alta",
  },
  media: {
    badge: "border-affidabilita-media/40 text-affidabilita-media",
    pieno: "bg-affidabilita-media",
  },
  bassa: {
    badge: "border-affidabilita-bassa/40 text-affidabilita-bassa",
    pieno: "bg-affidabilita-bassa",
  },
};

function Tacche({ piene, colore }: { piene: number; colore: string }) {
  return (
    <span aria-hidden className="flex gap-0.5">
      {Array.from({ length: TACCHE_TOTALI }, (_, i) => (
        <span
          key={i}
          className={cn("h-2 w-3 rounded-sm", i < piene ? colore : "bg-crema-scuro")}
        />
      ))}
    </span>
  );
}

/** Quanto fidarsi di una stima: livello, punteggio su 10 e, se serve, il perché. */
export function BadgeAffidabilita({
  livello,
  punteggio,
  mostraSpiegazione = false,
  className,
}: BadgeAffidabilitaProps) {
  const colori = COLORI[livello];
  const piene = punteggio === undefined ? undefined : tacchePiene(punteggio);

  return (
    <div className={cn("flex flex-col gap-1.5", className)}>
      <span
        className={cn(
          "inline-flex w-fit items-center gap-1.5 rounded-full border bg-carta px-2.5 py-1 text-xs font-semibold whitespace-nowrap",
          colori.badge,
        )}
      >
        <span aria-hidden className={cn("size-2 rounded-full", colori.pieno)} />
        Affidabilità {nomeLivello(livello)}
      </span>
      {piene !== undefined && (
        <span className="flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-inchiostro-tenue">
          <Tacche piene={piene} colore={colori.pieno} />
          {piene} su {TACCHE_TOTALI}
        </span>
      )}
      {mostraSpiegazione && (
        <p className="text-xs text-inchiostro-tenue">{spiegazioneLivello(livello)}</p>
      )}
    </div>
  );
}
