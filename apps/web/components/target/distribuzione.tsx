import type { Conteggio } from "@/lib/api/tipi";
import { formattaNumero } from "@/lib/formato";
import { larghezzaBarra } from "@/lib/target";

export interface DistribuzioneProps {
  titolo: string;
  gruppi: readonly Conteggio[];
}

/** Barre orizzontali: quanti clienti simulati ci sono in ogni gruppo, con il numero scritto. */
export function Distribuzione({ titolo, gruppi }: DistribuzioneProps) {
  return (
    <figure>
      <figcaption className="text-sm font-semibold">{titolo}</figcaption>
      <ul className="mt-2 grid gap-2">
        {gruppi.map((g) => (
          <li
            key={g.etichetta}
            className="grid grid-cols-[6.5rem_1fr_5.5rem] items-center gap-3 text-sm"
          >
            <span>{g.etichetta}</span>
            <span aria-hidden className="h-2 rounded-full bg-crema-scuro">
              <span
                className="block h-2 rounded-full bg-inchiostro"
                style={{ width: `${larghezzaBarra(g.profili, gruppi)}%` }}
              />
            </span>
            <span className="text-right tabular-nums">{formattaNumero(g.profili)} profili</span>
          </li>
        ))}
      </ul>
    </figure>
  );
}
