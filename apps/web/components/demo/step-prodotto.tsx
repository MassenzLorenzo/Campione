import { ImagePlus } from "lucide-react";
import { Chip } from "@/components/campione/chip";
import { Pannello } from "@/components/campione/pannello";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { prodotto } from "@/lib/demo/dati-finti";
import { formattaEuro } from "@/lib/formato";

const CLASSI_TEXTAREA =
  "min-h-20 w-full rounded-lg border border-input bg-transparent px-2.5 py-2 text-base outline-none focus-visible:border-ring focus-visible:ring-3 focus-visible:ring-ring/50 md:text-sm";

function SchedaProdotto() {
  return (
    <Pannello titolo="La scheda del prodotto">
      <div className="grid gap-5">
        <div className="grid gap-2">
          <Label htmlFor="nome">Nome del prodotto</Label>
          <Input id="nome" defaultValue={prodotto.nome} />
        </div>

        <div className="grid gap-2">
          <p id="categoria" className="text-sm font-medium">
            Categoria
          </p>
          <div role="group" aria-labelledby="categoria" className="flex flex-wrap gap-2">
            {prodotto.categorie.map((c) => (
              <Chip key={c.etichetta} selezionato={c.scelta}>
                {c.etichetta}
              </Chip>
            ))}
          </div>
        </div>

        <div className="grid gap-2">
          <Label htmlFor="descrizione">Descrizione</Label>
          <textarea
            id="descrizione"
            defaultValue={prodotto.descrizione}
            className={CLASSI_TEXTAREA}
          />
        </div>

        <div className="grid gap-2">
          <Label htmlFor="confezione">Confezione</Label>
          <Input id="confezione" defaultValue={prodotto.confezione} />
        </div>

        <div className="grid gap-2 sm:max-w-48">
          <Label htmlFor="prezzo">Prezzo indicativo (€)</Label>
          <Input
            id="prezzo"
            type="number"
            inputMode="decimal"
            defaultValue={prodotto.prezzoIndicativo}
          />
          <p className="text-xs text-inchiostro-tenue">
            È il punto di partenza: allo step 3 proviamo anche altri prezzi.
          </p>
        </div>

        <div className="flex items-center gap-3 rounded-lg border border-dashed border-input p-4 text-sm text-inchiostro-tenue">
          <ImagePlus aria-hidden className="size-5 shrink-0" />
          Foto della confezione (facoltativa): aiuta i clienti simulati a immaginarla.
        </div>
      </div>
    </Pannello>
  );
}

function AnteprimaClienti() {
  return (
    <Pannello titolo="Così lo vedranno i clienti simulati">
      <div className="rounded-lg border bg-crema p-4">
        <p className="text-xs font-semibold tracking-wide text-inchiostro-tenue uppercase">
          Cosmetica · prodotto nuovo
        </p>
        <p className="mt-1 font-titolo text-lg font-semibold">{prodotto.nome}</p>
        <p className="mt-2 text-sm">{prodotto.descrizione}</p>
        <p className="mt-2 text-sm text-inchiostro-tenue">{prodotto.confezione}</p>
        <p className="mt-3 font-semibold">{formattaEuro(prodotto.prezzoIndicativo)}</p>
      </div>
      <p className="mt-3 text-sm text-inchiostro-tenue">
        Ogni cliente simulato legge solo questa scheda, come se trovasse il prodotto
        sullo scaffale o in un negozio online. Non conosce il tuo marchio.
      </p>
    </Pannello>
  );
}

/** Step 1, scheda B1. */
export function StepProdotto() {
  return (
    <>
      <SchedaProdotto />
      <AnteprimaClienti />
    </>
  );
}
