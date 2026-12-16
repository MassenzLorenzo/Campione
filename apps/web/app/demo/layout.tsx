import type { ReactNode } from "react";
import Link from "next/link";

export default function LayoutDemo({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <>
      <header className="border-b bg-carta">
        <div className="mx-auto flex w-full max-w-6xl items-center justify-between gap-4 px-bordo py-3 md:px-8">
          <Link href="/" className="flex items-center gap-2 font-titolo font-semibold">
            <span aria-hidden className="size-4 rounded-[3px] border-2 border-inchiostro" />
            Campione
          </Link>
          <p className="hidden text-sm text-inchiostro-tenue md:block">
            Testa un prodotto nuovo prima di produrlo
          </p>
          <span className="rounded-full bg-arancio/10 px-2.5 py-1 text-xs font-semibold text-arancio">
            Demo con dati di esempio
          </span>
        </div>
      </header>
      {children}
    </>
  );
}
