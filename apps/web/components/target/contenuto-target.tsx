import { notFound } from "next/navigation";
import { Pannello } from "@/components/campione/pannello";
import { salvaTarget } from "@/components/target/azioni";
import { StepTarget } from "@/components/target/step-target";
import { leggiTarget } from "@/lib/api/target";

/** Contenuto dello step 2: legge il target salvato (o tutta Italia) e mostra i selettori. */
export async function ContenutoTarget({ testId }: { testId: string }) {
  const risultato = await leggiTarget(testId);
  if (risultato.esito === "non-trovato") notFound();
  if (risultato.esito === "errore") {
    return (
      <Pannello titolo="Non riusciamo a caricare il target">
        <p className="text-inchiostro-tenue">{risultato.messaggio}</p>
      </Pannello>
    );
  }
  return <StepTarget iniziale={risultato.dati} salva={salvaTarget.bind(null, testId)} />;
}
