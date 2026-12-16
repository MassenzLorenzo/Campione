import { AvvisoSimulati } from "@/components/campione/avviso-simulati";
import { CardRisultato } from "@/components/campione/card-risultato";
import { GraficoConBanda } from "@/components/campione/grafico-con-banda";
import { Pannello } from "@/components/campione/pannello";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  affidabilitaSimulazione,
  curvaPrezzo,
  prezzo,
  prodotto,
} from "@/lib/demo/dati-finti";
import { formattaEuro } from "@/lib/formato";

const { fasciaConsigliata } = prezzo;
const testoFascia = `${formattaEuro(fasciaConsigliata.da)}–${formattaEuro(fasciaConsigliata.a)}`;

function CurvaPrezzo() {
  return (
    <Pannello>
      <GraficoConBanda
        titolo="Quanti lo comprerebbero, a ogni prezzo"
        etichettaY="Clienti simulati che lo comprerebbero"
        etichettaX="Prezzo"
        formatoX="euro"
        formatoY="percentuale"
        fascia={{ ...fasciaConsigliata, etichetta: "Fascia consigliata" }}
        serie={[
          { id: "si", etichetta: "Lo comprerebbero", colore: "blu", punti: curvaPrezzo },
        ]}
        nota="Un prezzo più alto convince meno persone. La fascia consigliata è quella dove il prezzo e il numero di sì stanno meglio insieme."
      />
    </Pannello>
  );
}

function Riepilogo() {
  return (
    <div className="grid gap-4 sm:grid-cols-2">
      <div className="flex flex-col rounded-xl border bg-card p-card">
        <p className="text-sm text-inchiostro-tenue">Fascia di prezzo consigliata</p>
        <p className="mt-1 font-titolo text-numero font-semibold">{testoFascia}</p>
        <p className="mt-1.5 text-sm">
          Il tuo prezzo indicativo era {formattaEuro(prodotto.prezzoIndicativo)}: è dentro la
          fascia.
        </p>
      </div>
      <CardRisultato
        etichetta={`A ${formattaEuro(prezzo.scelto)} lo comprerebbe`}
        formato="percentuale"
        valore={prezzo.siAlPrezzoScelto.valore}
        intervallo={prezzo.siAlPrezzoScelto.intervallo}
        affidabilita={affidabilitaSimulazione}
      />
    </div>
  );
}

function PrezzoPerEta() {
  return (
    <Pannello titolo="Prezzo consigliato per fascia d'età">
      <table className="w-full text-sm">
        <thead>
          <tr className="border-b text-left text-inchiostro-tenue">
            <th scope="col" className="pb-2 font-medium">
              Fascia d&apos;età
            </th>
            <th scope="col" className="pb-2 text-right font-medium">
              Prezzo consigliato
            </th>
          </tr>
        </thead>
        <tbody>
          {prezzo.perEta.map((riga) => (
            <tr key={riga.etichetta} className="border-b last:border-0">
              <td className="py-2">{riga.etichetta}</td>
              <td className="py-2 text-right font-semibold">{formattaEuro(riga.prezzo)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <AvvisoSimulati argomento="segmenti" className="mt-4" />
    </Pannello>
  );
}

function SceltaPrezzo() {
  return (
    <Pannello titolo="Scegli il prezzo da testare">
      <div className="grid gap-2 sm:max-w-48">
        <Label htmlFor="prezzo-scelto">Prezzo (€)</Label>
        <Input
          id="prezzo-scelto"
          type="number"
          inputMode="decimal"
          defaultValue={prezzo.scelto}
        />
      </div>
      <p className="mt-2 text-sm text-inchiostro-tenue">
        Il prezzo scelto passa agli step successivi: lo chiediamo ai clienti simulati e
        lo usiamo per calcolare i margini.
      </p>
    </Pannello>
  );
}

/** Step 3, scheda C5. */
export function StepPricing() {
  return (
    <>
      <CurvaPrezzo />
      <Riepilogo />
      <PrezzoPerEta />
      <SceltaPrezzo />
    </>
  );
}
