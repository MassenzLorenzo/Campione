import { AvvisoSimulati } from "@/components/campione/avviso-simulati";
import { BadgeAffidabilita } from "@/components/campione/badge-affidabilita";
import { CardRisultato } from "@/components/campione/card-risultato";
import { LinkBottone } from "@/components/campione/link-bottone";
import { Pannello } from "@/components/campione/pannello";
import {
  affidabilitaSimulazione,
  costi,
  margini,
  risposte,
  scenari,
  verdetto,
  type Scenario,
  type Verdetto,
} from "@/lib/demo/dati-finti";
import { indirizzoStepDemo } from "@/lib/demo/step-demo";
import {
  formattaEuro,
  formattaIntervallo,
  formattaPercentuale,
  formattaPezzi,
} from "@/lib/formato";
import { cn } from "@/lib/utils";

const OPZIONI_VERDETTO: {
  id: Verdetto;
  nome: string;
  testo: string;
  scelta: string;
}[] = [
  {
    id: "lancia",
    nome: "Lancia",
    testo: "I numeri reggono: puoi preparare la produzione.",
    scelta: "border-verde bg-verde/10",
  },
  {
    id: "modifica",
    nome: "Modifica",
    testo: "Il prodotto piace, ma qualcosa va cambiato prima di produrlo.",
    scelta: "border-affidabilita-media bg-affidabilita-media/10",
  },
  {
    id: "fermati",
    nome: "Fermati",
    testo: "Troppo pochi sì o margini troppo bassi: meglio non produrlo così.",
    scelta: "border-affidabilita-bassa bg-affidabilita-bassa/10",
  },
];

function RiquadroVerdetto() {
  return (
    <Pannello titolo="Il verdetto">
      <ul className="grid gap-3 sm:grid-cols-3">
        {OPZIONI_VERDETTO.map((o) => {
          const scelta = o.id === verdetto.scelta;
          return (
            <li
              key={o.id}
              aria-current={scelta ? "true" : undefined}
              className={cn(
                "rounded-lg border p-3",
                scelta ? ["border-2", o.scelta] : "text-inchiostro-tenue",
              )}
            >
              <p className="font-titolo font-semibold text-inchiostro">
                {o.nome}
                {scelta && <span className="sr-only"> (verdetto di questo test)</span>}
              </p>
              <p className="mt-1 text-sm">{o.testo}</p>
            </li>
          );
        })}
      </ul>
      <p className="mt-4">
        <strong>Perché:</strong> {verdetto.motivo}
      </p>
    </Pannello>
  );
}

function Riepilogo() {
  return (
    <div className="grid gap-4 sm:grid-cols-2">
      <CardRisultato
        etichetta="Lo comprerebbe"
        formato="percentuale"
        valore={risposte.si.valore}
        intervallo={risposte.si.intervallo}
        affidabilita={affidabilitaSimulazione}
      />
      <CardRisultato etichetta="Prezzo scelto" formato="euro" valore={costi.prezzo} />
      <CardRisultato
        etichetta="Guadagno per pezzo"
        formato="euro"
        valore={margini.perPezzo}
        intervallo={margini.perPezzoIntervallo}
      />
      <CardRisultato
        etichetta="Pezzi per rientrare dei costi"
        formato="pezzi"
        valore={margini.pareggio}
        intervallo={margini.pareggioIntervallo}
      />
    </div>
  );
}

function SchedaScenario({ scenario }: { scenario: Scenario }) {
  return (
    <li
      className={cn(
        "flex flex-col gap-2 rounded-lg border bg-crema p-4",
        scenario.attuale && "border-2 border-inchiostro",
      )}
    >
      <p className="text-sm text-inchiostro-tenue">
        {scenario.nome}
        {scenario.attuale && " · attuale"}
      </p>
      <p className="font-titolo text-2xl font-semibold">{formattaEuro(scenario.prezzo)}</p>
      <p className="text-sm">{scenario.descrizione}</p>
      <dl className="mt-1 grid gap-1 text-sm">
        <div>
          <dt className="inline">Lo comprerebbe: </dt>
          <dd className="inline font-semibold">{formattaPercentuale(scenario.si.valore)}</dd>
          <dd className="text-xs text-inchiostro-tenue">
            {formattaIntervallo(scenario.si.intervallo, "percentuale")}
          </dd>
        </div>
        <div>
          <dt className="inline">Pareggio: </dt>
          <dd className="inline font-semibold">{formattaPezzi(scenario.pareggio)}</dd>
        </div>
      </dl>
      <BadgeAffidabilita className="mt-auto pt-2" {...scenario.affidabilita} />
    </li>
  );
}

const MODIFICHE = [
  { etichetta: "Cambia prezzo", step: 3 },
  { etichetta: "Cambia target", step: 2 },
  { etichetta: "Cambia confezione", step: 1 },
] as const;

function Scenari() {
  return (
    <Pannello titolo="Confronta gli scenari">
      <ul className="grid gap-3 md:grid-cols-3">
        {scenari.map((s) => (
          <SchedaScenario key={s.id} scenario={s} />
        ))}
      </ul>
      <p className="mt-4 text-sm text-inchiostro-tenue">
        Lo scenario C usa solo una parte del target: con meno profili la stima è meno
        affidabile.
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        {MODIFICHE.map((m) => (
          <LinkBottone
            key={m.etichetta}
            href={indirizzoStepDemo(m.step)}
            variante="outline"
            className="h-9 px-3"
          >
            {m.etichetta}
          </LinkBottone>
        ))}
      </div>
    </Pannello>
  );
}

/** Step 7, scheda B7 con il verdetto lancia / modifica / fermati. */
export function StepReview() {
  return (
    <>
      <RiquadroVerdetto />
      <Riepilogo />
      <Scenari />
      <AvvisoSimulati argomento="ottimismo" />
      <p className="rounded-xl border border-dashed border-input p-4 text-sm">
        Prossimo passo: verifica con persone vere (step 6). Nel prototipo si fa a mano,
        importando le risposte di 15–20 persone.
      </p>
    </>
  );
}
