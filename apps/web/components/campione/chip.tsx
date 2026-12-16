import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

export interface ChipProps {
  children: ReactNode;
  selezionato?: boolean;
}

/** Un'opzione a pillola, come nelle schede B1 e B2. Solo visiva: non è un pulsante. */
export function Chip({ children, selezionato = false }: ChipProps) {
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-full border px-3 py-1 text-sm",
        selezionato
          ? "border-inchiostro bg-inchiostro text-carta"
          : "border-input bg-carta text-inchiostro",
      )}
    >
      {children}
      {selezionato && <span className="sr-only"> (scelto)</span>}
    </span>
  );
}
