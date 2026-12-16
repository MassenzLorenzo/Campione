import { CardRisultato } from "@/components/campione/card-risultato";
import { GraficoConBanda } from "@/components/campione/grafico-con-banda";
import { Pannello } from "@/components/campione/pannello";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { costi, margini, serieGuadagno } from "@/lib/demo/dati-finti";
import { formattaEuro, formattaIntervallo, formattaPercentuale } from "@/lib/formato";

const CAMPI = [
  { id: "costo-pezzo", etichetta: "Costo per pezzo (€)", valore: costi.costoPerPezzo },
  { id: "commissioni", etichetta: "Commissioni sulla vendita (%)", valore: costi.commissioniPercento },
  { id: "costi-lancio", etichetta: "Costi di lancio (€)", valore: costi.costiDiLancio },
];

function Costi() {
  return (
    <Pannello titolo="I tuoi costi">
      <div className="grid gap-4 sm:grid-cols-2">
        <div className="grid gap-2">
          <Label htmlFor="prezzo-vendita">Prezzo di vendita (€)</Label>
          <Input id="prezzo-vendita" type="number" defaultValue={costi.prezzo} readOnly />
          <p className="text-xs text-inchiostro-tenue">Scelto allo step 3.</p>
        </div>
        {CAMPI.map((campo) => (
          <div key={campo.id} className="grid gap-2">
            <Label htmlFor={campo.id}>{campo.etichetta}</Label>
            <Input id={campo.id} type="number" inputMode="decimal" defaultValue={campo.valore} />
          </div>
        ))}
      </div>
      <p className="mt-3 text-sm text-inchiostro-tenue">
        Il costo per pezzo non è ancora sicuro: lo consideriamo{" "}
        {formattaIntervallo(costi.costoPerPezzoIntervallo, "euro")}. Per questo i risultati
        hanno un margine d&apos;errore.
      </p>
    </Pannello>
  );
}

function Risultati() {
  return (
    <div className="grid gap-4 sm:grid-cols-2">
      <CardRisultato
        evidenziata
        etichetta="Guadagno per pezzo venduto"
        formato="euro"
        valore={margini.perPezzo}
        intervallo={margini.perPezzoIntervallo}
        nota={`Circa il ${formattaPercentuale(margini.percentualeDelPrezzo)} del prezzo. A 1.000 pezzi guadagni ${formattaEuro(margini.guadagnoAMillePezzi)}.`}
      />
      <CardRisultato
        etichetta="Pezzi da vendere per rientrare dei costi"
        formato="pezzi"
        valore={margini.pareggio}
        intervallo={margini.pareggioIntervallo}
        nota="Sotto questa quantità sei in perdita."
      />
    </div>
  );
}

function Grafico() {
  return (
    <Pannello>
      <GraficoConBanda
        titolo="Quanto guadagni in totale, a seconda dei pezzi venduti"
        etichettaY="Guadagno totale"
        etichettaX="Pezzi venduti"
        formatoX="numero"
        formatoY="euro"
        lineaY={{ y: 0, etichetta: "Pareggio" }}
        serie={serieGuadagno}
        nota={`Qui il margine d'errore viene dal costo per pezzo, che può andare da ${formattaEuro(costi.costoPerPezzoIntervallo.min)} a ${formattaEuro(costi.costoPerPezzoIntervallo.max)}.`}
      />
    </Pannello>
  );
}

/** Step 5, scheda D6. */
export function StepMargini() {
  return (
    <>
      <Costi />
      <Risultati />
      <Grafico />
      <p className="rounded-xl border border-dashed border-input p-4 text-sm">
        Questi conti usano solo i costi che hai inserito: Campione non prevede quanti pezzi
        venderai. Ricorda che un prezzo più alto convince meno persone: guarda anche i sì
        dello step 4.
      </p>
    </>
  );
}
