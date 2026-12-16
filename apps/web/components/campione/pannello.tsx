import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

export interface PannelloProps {
  titolo?: string;
  children: ReactNode;
  className?: string;
}

/** Il riquadro chiaro con bordo che contiene ogni blocco di uno step. */
export function Pannello({ titolo, children, className }: PannelloProps) {
  return (
    <section className={cn("rounded-xl border bg-card p-card", className)}>
      {titolo && (
        <h2 className="mb-4 text-titolo-sezione font-semibold">{titolo}</h2>
      )}
      {children}
    </section>
  );
}
