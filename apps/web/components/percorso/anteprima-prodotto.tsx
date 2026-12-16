import { Pannello } from "@/components/campione/pannello";
import { formattaEuro } from "@/lib/formato";
import { etichettaCategoria, leggiPrezzo, type ValoriScheda } from "@/lib/prodotto/scheda";

/** Testo grigio al posto di un campo ancora vuoto. */
function Vuoto({ children }: { children: string }) {
  return <span className="text-inchiostro-tenue italic">{children}</span>;
}

/** Step 1: la scheda come la leggeranno i clienti simulati, aggiornata mentre si scrive. */
export function AnteprimaProdotto({ valori }: { valori: ValoriScheda }) {
  const categoria = etichettaCategoria(valori.categoria);
  const prezzo = leggiPrezzo(valori.prezzo);

  return (
    <Pannello titolo="Così lo vedranno i clienti simulati">
      <div className="rounded-lg border bg-crema p-4">
        <p className="text-xs font-semibold tracking-wide text-inchiostro-tenue uppercase">
          {categoria ?? "Categoria"} · prodotto nuovo
        </p>
        <p className="mt-1 font-titolo text-lg font-semibold break-words">
          {valori.nome.trim() || <Vuoto>Nome del prodotto</Vuoto>}
        </p>
        <p className="mt-2 text-sm break-words whitespace-pre-line">
          {valori.descrizione.trim() || <Vuoto>Descrizione</Vuoto>}
        </p>
        <p className="mt-2 text-sm break-words text-inchiostro-tenue">
          {valori.confezione.trim() || <Vuoto>Confezione</Vuoto>}
        </p>
        <p className="mt-3 font-semibold">
          {prezzo !== null ? formattaEuro(prezzo) : <Vuoto>Prezzo</Vuoto>}
        </p>
        <p className="mt-1 text-sm break-words text-inchiostro-tenue">
          {valori.canale_vendita.trim() ? (
            <>In vendita: {valori.canale_vendita.trim()}</>
          ) : (
            <Vuoto>Dove si compra</Vuoto>
          )}
        </p>
      </div>
      <p className="mt-3 text-sm text-inchiostro-tenue">
        Ogni cliente simulato legge solo questa scheda, come se trovasse il prodotto sullo
        scaffale o in un negozio online. Non conosce il tuo marchio.
      </p>
    </Pannello>
  );
}
