import { Suspense } from "react";

import { LinkBottone } from "@/components/campione/link-bottone";
import { Badge } from "@/components/ui/badge";
import { getApiHealth } from "@/lib/health";

async function ApiStatus() {
  const health = await getApiHealth();

  if (health === "ok") {
    return <Badge>API raggiungibile</Badge>;
  }
  return <Badge variant="destructive">API non raggiungibile</Badge>;
}

export default function Home() {
  return (
    <main className="mx-auto flex w-full max-w-2xl flex-1 flex-col gap-6 px-6 py-24">
      <h1 className="text-3xl font-semibold tracking-tight">Campione</h1>
      <p className="text-muted-foreground">
        Simula i clienti prima di produrre: scopri se un prodotto nuovo venderà, a quale prezzo e
        con quale margine.
      </p>
      <div>
        <LinkBottone href="/test/nuovo">Inizia un nuovo test</LinkBottone>
      </div>
      <div className="flex items-center gap-3 text-sm">
        <span>Stato del servizio:</span>
        <Suspense fallback={<Badge variant="secondary">Controllo in corso…</Badge>}>
          <ApiStatus />
        </Suspense>
      </div>
    </main>
  );
}
