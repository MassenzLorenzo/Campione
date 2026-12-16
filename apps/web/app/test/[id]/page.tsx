import { Suspense } from "react";
import { notFound, redirect } from "next/navigation";
import { Caricamento } from "@/components/percorso/caricamento";
import { ErroreApi } from "@/components/percorso/errore-api";
import { leggiTest } from "@/lib/api/test";
import { indirizzoStep, stepRaggiunto } from "@/lib/navigazione";

type Parametri = Promise<{ id: string }>;

async function ApriStepRaggiunto({ params }: { params: Parametri }) {
  const { id } = await params;
  const risultato = await leggiTest(id);
  if (risultato.esito === "non-trovato") notFound();
  if (risultato.esito === "errore") return <ErroreApi messaggio={risultato.messaggio} />;
  redirect(indirizzoStep(id, stepRaggiunto(risultato.test.step_corrente)));
}

/** /test/[id] apre lo step più avanzato raggiunto. */
export default function PaginaTest({ params }: { params: Parametri }) {
  return (
    <Suspense fallback={<Caricamento />}>
      <ApriStepRaggiunto params={params} />
    </Suspense>
  );
}
