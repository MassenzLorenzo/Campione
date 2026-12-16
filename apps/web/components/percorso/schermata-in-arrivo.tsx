import { Pannello } from "@/components/campione/pannello";
import { SCHERMATA_IN_ARRIVO } from "@/lib/navigazione";
import { trovaStep, type NumeroStep } from "@/lib/percorso";

/** Segnaposto del contenuto di uno step finché non arriva la sua schermata vera. */
export function SchermataInArrivo({ numero }: { numero: NumeroStep }) {
  const step = trovaStep(numero);
  return (
    <Pannello titolo="Schermata in costruzione">
      <p className="text-inchiostro-tenue">
        {step.manuale
          ? "Nel prototipo questo step si fa a mano. "
          : "Questa parte del percorso è ancora in costruzione. "}
        Puoi già passare allo step successivo o tornare a quelli precedenti.
      </p>
      <p className="mt-3 text-xs text-inchiostro-tenue">
        In arrivo con {SCHERMATA_IN_ARRIVO[numero]}.
      </p>
    </Pannello>
  );
}
