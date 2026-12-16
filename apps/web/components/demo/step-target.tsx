import { Chip } from "@/components/campione/chip";
import { Pannello } from "@/components/campione/pannello";
import { target, type Opzione } from "@/lib/demo/dati-finti";
import { cn } from "@/lib/utils";

const PROFILI_PER_PALLINO = 5;

const SFONDO_GRUPPO = { verde: "bg-verde", arancio: "bg-arancio" } as const;

function GruppoOpzioni({
  id,
  titolo,
  opzioni,
}: {
  id: string;
  titolo: string;
  opzioni: readonly Opzione[];
}) {
  return (
    <div className="grid gap-2">
      <p id={id} className="text-sm font-medium">
        {titolo}
      </p>
      <div role="group" aria-labelledby={id} className="flex flex-wrap gap-2">
        {opzioni.map((o) => (
          <Chip key={o.etichetta} selezionato={o.scelta}>
            {o.etichetta}
          </Chip>
        ))}
      </div>
    </div>
  );
}

function SceltaTarget() {
  return (
    <Pannello titolo="A chi vuoi venderlo?">
      <div className="grid gap-5">
        <GruppoOpzioni id="eta" titolo="Fascia d'età" opzioni={target.fasceEta} />
        <GruppoOpzioni id="zona" titolo="Zona" opzioni={target.zone} />
        <GruppoOpzioni id="genere" titolo="Genere" opzioni={target.generi} />
        <p className="text-sm text-inchiostro-tenue">
          Non sai chi scegliere? Lascia tutto aperto: il test usa tutti gli italiani adulti.
        </p>
      </div>
    </Pannello>
  );
}

function PanelloSimulato() {
  const pallini = target.perEta.flatMap((gruppo) =>
    Array.from({ length: Math.round(gruppo.profili / PROFILI_PER_PALLINO) }, () => gruppo.colore),
  );

  return (
    <Pannello titolo={`${target.clientiSimulati} clienti simulati pronti`}>
      <div aria-hidden className="flex flex-wrap gap-1.5">
        {pallini.map((colore, i) => (
          <span key={i} className={cn("size-4 rounded-full", SFONDO_GRUPPO[colore])} />
        ))}
      </div>
      <ul className="mt-4 flex flex-wrap gap-x-6 gap-y-2 text-sm">
        {target.perEta.map((g) => (
          <li key={g.etichetta} className="flex items-center gap-2">
            <span aria-hidden className={cn("size-3 rounded-full", SFONDO_GRUPPO[g.colore])} />
            {g.etichetta}: <strong>{g.profili} profili</strong>
          </li>
        ))}
      </ul>

      <h3 className="mt-6 text-sm font-semibold">Da dove vengono</h3>
      <ul className="mt-2 grid gap-2">
        {target.perZona.map((z) => (
          <li key={z.etichetta} className="grid grid-cols-[6rem_1fr_5rem] items-center gap-3 text-sm">
            <span>{z.etichetta}</span>
            <span aria-hidden className="h-2 rounded-full bg-crema-scuro">
              <span
                className="block h-2 rounded-full bg-inchiostro"
                style={{ width: `${(z.profili / target.clientiSimulati) * 100}%` }}
              />
            </span>
            <span className="text-right">{z.profili} profili</span>
          </li>
        ))}
      </ul>

      <p className="mt-5 text-sm text-inchiostro-tenue">
        Ogni pallino vale {PROFILI_PER_PALLINO} profili. I profili rispecchiano la
        popolazione italiana del target scelto. Qui i numeri sono di esempio.
      </p>
    </Pannello>
  );
}

/** Step 2, scheda B2. */
export function StepTarget() {
  return (
    <>
      <SceltaTarget />
      <PanelloSimulato />
    </>
  );
}
