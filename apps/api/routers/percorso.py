"""Percorso del test: salva lo step più avanzato raggiunto (APP-02).

`step_corrente` è lo step più avanzato raggiunto, non quello che l'utente sta guardando
(quello è nell'indirizzo della pagina). Per questo non torna mai indietro: tornare a uno
step precedente e ripremere Avanti non fa perdere gli step già fatti.
"""

from fastapi import APIRouter, HTTPException, status

from routers.prodotto import NOT_FOUND_RESPONSE, SessionDep, get_test_or_404, leggi_test
from schemas.percorso import StepInput
from schemas.prodotto import Test

router = APIRouter(tags=["percorso"])

SALTO_RESPONSE: dict[int | str, dict[str, str]] = {
    status.HTTP_409_CONFLICT: {"description": "Si può avanzare di un solo step alla volta"}
}


@router.put("/test/{test_id}/step", responses={**NOT_FOUND_RESPONSE, **SALTO_RESPONSE})
def aggiorna_step(test_id: str, dati: StepInput, session: SessionDep) -> Test:
    """Salva lo step raggiunto con Avanti. Si avanza di uno step alla volta."""
    test = get_test_or_404(session, test_id)
    if dati.step > test.step_corrente + 1:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Non si può saltare uno step: prima completa lo step {test.step_corrente}.",
        )
    test.step_corrente = max(test.step_corrente, dati.step)
    session.commit()
    return leggi_test(test_id, session)
