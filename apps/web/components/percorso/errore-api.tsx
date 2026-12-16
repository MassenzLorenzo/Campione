import { Pannello } from "@/components/campione/pannello";

/** Messaggio mostrato quando l'API non risponde o risponde in modo inatteso. */
export function ErroreApi({ messaggio }: { messaggio: string }) {
  return (
    <main className="mx-auto w-full max-w-3xl px-bordo py-sezione">
      <Pannello titolo="Qualcosa non ha funzionato">
        <p className="text-inchiostro-tenue">{messaggio}</p>
      </Pannello>
    </main>
  );
}
