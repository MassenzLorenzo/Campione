import type { ReactNode } from "react";
import { cn } from "@/lib/utils";
import type { Affidabilita } from "@/lib/affidabilita";
import {
  formatta,
  formattaIntervallo,
  type FormatoNumero,
  type Intervallo,
} from "@/lib/formato";
import { BadgeAffidabilita } from "./badge-affidabilita";

interface PropsComuni {
  etichetta: string;
  nota?: ReactNode;
  /** Bordo scuro: il risultato principale della pagina. */
  evidenziata?: boolean;
  className?: string;
}

/**
 * Una percentuale arriva sempre con il suo intervallo e l'affidabilità
 * (regola 5 di CLAUDE.md): il tipo non permette di ometterli.
 */
interface PropsPercentuale extends PropsComuni {
  formato: "percentuale";
  valore: number;
  intervallo: Intervallo;
  affidabilita: Affidabilita;
}

interface PropsAltroValore extends PropsComuni {
  formato: Exclude<FormatoNumero, "percentuale">;
  valore: number;
  intervallo?: Intervallo;
  affidabilita?: Affidabilita;
}

export type CardRisultatoProps = PropsPercentuale | PropsAltroValore;

/** Un numero chiave con il suo margine d'errore e quanto fidarsi. */
export function CardRisultato(props: CardRisultatoProps) {
  const { etichetta, valore, formato, intervallo, affidabilita, nota } = props;
  return (
    <div
      className={cn(
        "flex flex-col rounded-xl border bg-card p-card",
        props.evidenziata && "border-2 border-inchiostro",
        props.className,
      )}
    >
      <p className="text-sm text-inchiostro-tenue">{etichetta}</p>
      <p className="mt-1 font-titolo text-numero font-semibold">
        {formatta(valore, formato)}
      </p>
      {intervallo && (
        <p className="mt-1.5 text-sm">
          Margine d&apos;errore: {formattaIntervallo(intervallo, formato)}
        </p>
      )}
      {affidabilita && <BadgeAffidabilita className="mt-3" {...affidabilita} />}
      {nota && <div className="mt-3 text-sm text-inchiostro-tenue">{nota}</div>}
    </div>
  );
}
