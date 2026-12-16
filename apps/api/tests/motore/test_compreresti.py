import pytest

from motore.compreresti import (
    RispostaCliente,
    classe,
    distribuzione_media,
    quote,
    quote_per_fascia,
)
from motore.profili import FasciaEta, Profilo
from motore.ssr import Pmf

SI: Pmf = (0.0, 0.0, 0.1, 0.4, 0.5)
FORSE: Pmf = (0.1, 0.1, 0.6, 0.1, 0.1)
NO: Pmf = (0.5, 0.4, 0.1, 0.0, 0.0)


def _risposta(distribuzione: Pmf, eta: int = 30, fascia: FasciaEta = "25-34") -> RispostaCliente:
    profilo = Profilo(
        id=1,
        eta=eta,
        fascia_eta=fascia,
        sesso="F",
        ripartizione="centro",
        quinto_reddito=3,
        posizione="solo",
    )
    return RispostaCliente(profilo, "commento", distribuzione, classe(distribuzione))


def test_classe_e_la_risposta_piu_probabile() -> None:
    assert classe(SI) == "si"
    assert classe(FORSE) == "forse"
    assert classe(NO) == "no"


def test_pareggi_forse_poi_no() -> None:
    assert classe((0.2, 0.2, 0.2, 0.2, 0.2)) == "no"  # no 0.4, forse 0.2, sì 0.4: vince no
    assert classe((0.25, 0.0, 0.5, 0.0, 0.25)) == "forse"


def test_quote_sommano_le_probabilita_non_le_classi() -> None:
    risultato = quote([_risposta(SI), _risposta(NO)])

    assert risultato.si == pytest.approx((0.9 + 0.0) / 2)
    assert risultato.forse == pytest.approx(0.1)
    assert risultato.no == pytest.approx((0.0 + 0.9) / 2)
    assert risultato.si + risultato.forse + risultato.no == pytest.approx(1)
    assert risultato.n_risposte == 2


def test_quote_per_fascia_nell_ordine_delle_fasce() -> None:
    risposte = [
        _risposta(NO, 70, "65-74"),
        _risposta(SI, 20, "18-24"),
        _risposta(SI, 22, "18-24"),
    ]

    per_fascia = quote_per_fascia(risposte)

    assert list(per_fascia) == ["18-24", "65-74"]
    assert per_fascia["18-24"].si == pytest.approx(0.9)
    assert per_fascia["18-24"].n_risposte == 2
    assert per_fascia["65-74"].no == pytest.approx(0.9)


def test_distribuzione_media() -> None:
    media = distribuzione_media([_risposta(SI), _risposta(NO)])

    assert media == pytest.approx((0.25, 0.2, 0.1, 0.2, 0.25))


def test_errore_senza_risposte() -> None:
    with pytest.raises(ValueError, match="servono risposte"):
        quote([])
    with pytest.raises(ValueError, match="servono risposte"):
        distribuzione_media([])
