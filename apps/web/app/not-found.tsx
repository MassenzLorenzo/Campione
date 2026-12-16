import Link from "next/link";

export default function PaginaNonTrovata() {
  return (
    <main className="mx-auto flex w-full max-w-3xl flex-1 flex-col justify-center px-bordo py-16">
      <h1 className="text-titolo-pagina font-semibold">Pagina non trovata</h1>
      <p className="mt-4 text-inchiostro-tenue">
        Questo indirizzo non esiste. Nella demo del percorso ci sono gli step 1, 2, 3, 4, 5 e 7.
      </p>
      <div className="mt-6 flex gap-6 font-semibold underline">
        <Link href="/">Vai alla home</Link>
        <Link href="/demo/step/1">Apri la demo</Link>
      </div>
    </main>
  );
}
