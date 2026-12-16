"""Prompt che chiede a un cliente simulato un commento sul prodotto (MOT-02).

Il cliente vede la stessa scheda e risponde alla stessa domanda del questionario di VAL-01
(data/validazione/questionario.md): solo testo, prezzo con la virgola, "Lo compreresti?
Perché sì o perché no?". Così in VAL-02 i commenti simulati e quelli veri si confrontano
alla pari. Non si chiede un voto: il voto lo ricava SSR dal commento (ADR 0003).

Se il testo cambia, aggiornare VERSIONE_PROMPT: ogni run la salva (regola 4).
"""

from dataclasses import dataclass

from motore.profili import Profilo, descrivi
from motore.scheda import SchedaProdotto

VERSIONE_PROMPT = "compreresti-v1"


@dataclass(frozen=True)
class PromptCommento:
    sistema: str
    utente: str


def formatta_prezzo(prezzo: float) -> str:
    """9.1 -> "9,10 €", come nel questionario."""
    return f"{prezzo:.2f}".replace(".", ",") + " €"


def _sistema(profilo: Profilo) -> str:
    sincero = "sincera" if profilo.sesso == "F" else "sincero"
    return (
        f"{descrivi(profilo)}\n\n"
        "Rispondi come risponderebbe questa persona, in italiano e in prima persona. "
        f"Sii {sincero}: puoi anche dire che non ti interessa o che costa troppo. "
        "Scrivi due o tre frasi, senza dare un voto o un numero."
    )


def _utente(scheda: SchedaProdotto, prezzo: float) -> str:
    return (
        "Stai facendo la spesa o navigando online e trovi questo prodotto.\n\n"
        f"{scheda.nome}\n"
        f"{scheda.descrizione}\n\n"
        f"Confezione: {scheda.confezione}\n"
        f"Prezzo: {formatta_prezzo(prezzo)}\n"
        f"Dove si compra: {scheda.canale_vendita}\n\n"
        f"Cosa ne pensi di «{scheda.nome}»? Lo compreresti? Perché sì o perché no?"
    )


def crea_prompt(
    scheda: SchedaProdotto, profilo: Profilo, prezzo: float | None = None
) -> PromptCommento:
    """Il prompt per un cliente. Il prezzo di default è quello indicativo della scheda."""
    prezzo_mostrato = scheda.prezzo_indicativo if prezzo is None else prezzo
    if prezzo_mostrato <= 0:
        raise ValueError("Il prezzo deve essere maggiore di zero.")
    return PromptCommento(sistema=_sistema(profilo), utente=_utente(scheda, prezzo_mostrato))
