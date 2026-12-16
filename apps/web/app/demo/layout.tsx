import type { ReactNode } from "react";
import { Testata } from "@/components/campione/testata";

export default function LayoutDemo({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <>
      <Testata
        etichetta={
          <span className="rounded-full bg-arancio/10 px-2.5 py-1 text-xs font-semibold text-arancio">
            Demo con dati di esempio
          </span>
        }
      />
      {children}
    </>
  );
}
