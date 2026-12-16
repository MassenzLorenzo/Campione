import { AvvisoSimulati } from "@/components/campione/avviso-simulati";
import { BadgeAffidabilita } from "@/components/campione/badge-affidabilita";
import { CardRisultato } from "@/components/campione/card-risultato";
import { Pannello } from "@/components/campione/pannello";
import { affidabilitaSimulazione, risposte, target } from "@/lib/demo/dati-finti";
import { formattaIntervallo, formattaPercentuale } from "@/lib/formato";
import { cn } from "@/lib/utils";

const BARRE = [
  { etichetta: "Sì", dato: risposte.si, sfondo: "bg-blu text-carta" },
  { etichetta: "Forse", dato: risposte.forse, sfondo: "bg-blu/25 text-inchiostro" },
  { etichetta: "No", dato: risposte.no, sfondo: "bg-crema-scuro text-inchiostro" },
];

const descrizioneBarra = BARRE.map(
  (b) => `${b.etichetta} ${formattaPercentuale(b.dato.valore)}`,
).join(", ");

function Risposte() {
  return (
    <Pannello titolo="Le risposte dei clienti simulati">
      <div
        role="img"
        aria-label={descrizioneBarra}
        className="flex h-11 overflow-hidden rounded-lg text-sm font-semibold"
      >
        {BARRE.map((b) => (
          <span
            key={b.etichetta}
            className={cn("flex items-center justify-center", b.sfondo)}
            style={{ width: `${b.dato.valore}%` }}
          >
            {b.etichetta} {formattaPercentuale(b.dato.valore)}
          </span>
        ))}
      </div>
      <ul className="mt-3 grid gap-1 text-sm sm:grid-cols-3">
        {BARRE.map((b) => (
          <li key={b.etichetta}>
            <strong>{b.etichetta}</strong>: {formattaIntervallo(b.dato.intervallo, "percentuale")}
          </li>
        ))}
      </ul>
      <p className="mt-1 text-xs text-inchiostro-tenue">
        Gli intervalli sono il margine d&apos;errore di ogni risposta.
      </p>
      <BadgeAffidabilita className="mt-4" {...affidabilitaSimulazione} mostraSpiegazione />
      <p className="mt-4 text-sm text-inchiostro-tenue">
        Hanno risposto {target.clientiSimulati} clienti simulati del tuo target (30–59 anni,
        tutta Italia).
      </p>
    </Pannello>
  );
}

function Commenti() {
  return (
    <Pannello titolo="Perché dicono sì o no">
      <ul className="grid gap-3 md:grid-cols-3">
        {risposte.commenti.map((c) => (
          <li key={c.profilo} className="flex flex-col gap-2 rounded-lg border bg-crema p-4">
            <span className="w-fit rounded-full bg-inchiostro px-2 py-0.5 text-xs font-semibold text-carta">
              {c.risposta}
            </span>
            <p className="text-sm">«{c.testo}»</p>
            <p className="mt-auto text-xs text-inchiostro-tenue">
              {c.profilo} · cliente simulato
            </p>
          </li>
        ))}
      </ul>
    </Pannello>
  );
}

/** Step 4, scheda C6. */
export function StepCompreresti() {
  return (
    <>
      <div className="grid gap-4 sm:grid-cols-2">
        <CardRisultato
          evidenziata
          etichetta="Lo comprerebbe"
          formato="percentuale"
          valore={risposte.si.valore}
          intervallo={risposte.si.intervallo}
          affidabilita={affidabilitaSimulazione}
        />
        <AvvisoSimulati argomento="ottimismo" />
      </div>
      <Risposte />
      <Commenti />
    </>
  );
}
