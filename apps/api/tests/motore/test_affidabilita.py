import random

import pytest

from motore.affidabilita import (
    PROFILI_ALTA,
    PROFILI_MEDIA,
    RIPETIZIONI,
    Pmf,
    indice,
    quote_profilo,
    seed_ripetizioni,
    stima_si_forse_no,
)
from schemas.compreresti import si_forse_no_da_motore
from schemas.comuni import Percentuale


def _pmf_finta(rng: random.Random) -> list[float]:
    """Distribuzione 1–5 inventata, sbilanciata verso un voto a caso."""
    centro = rng.randint(1, 5)
    pesi = [rng.uniform(0.5, 1.5) * (3 if voto == centro else 1) for voto in range(1, 6)]
    totale = sum(pesi)
    return [p / totale for p in pesi]


def _ripetizioni(n_profili: int, seed: int = 1) -> list[list[Pmf]]:
    rng = random.Random(seed)
    return [[_pmf_finta(rng) for _ in range(n_profili)] for _ in range(RIPETIZIONI)]


def test_quote_profilo_segue_la_mappatura_dell_adr_0003() -> None:
    si, forse, no = quote_profilo([0.1, 0.2, 0.3, 0.25, 0.15])
    assert si == pytest.approx(0.4)
    assert forse == pytest.approx(0.3)
    assert no == pytest.approx(0.3)


@pytest.mark.parametrize(
    "pmf",
    [[0.5, 0.5], [0.5, 0.5, 0.1, 0.0, 0.0], [1.2, -0.2, 0.0, 0.0, 0.0]],
)
def test_quote_profilo_rifiuta_distribuzioni_sbagliate(pmf: list[float]) -> None:
    with pytest.raises(ValueError):
        quote_profilo(pmf)


def test_seed_ripetizioni_sono_tre_e_diversi() -> None:
    assert seed_ripetizioni(42) == [42, 43, 44]


@pytest.mark.parametrize(
    ("ampiezza", "n_profili", "livello", "punteggio"),
    [
        (0.0, 200, "alta", 10.0),
        (4.0, 200, "alta", 8.8),
        (10.0, 200, "alta", 7.0),
        (10.1, 200, "media", 6.9),
        (20.0, 200, "media", 4.0),
        (20.1, 200, "bassa", 3.9),
        (50.0, 200, "bassa", 0.0),
        (2.0, PROFILI_ALTA - 1, "media", 6.0),
        (2.0, PROFILI_MEDIA, "media", 6.0),
        (2.0, PROFILI_MEDIA - 1, "bassa", 3.0),
        (25.0, 10, "bassa", 2.5),
    ],
)
def test_indice_dipende_da_ampiezza_e_profili(
    ampiezza: float, n_profili: int, livello: str, punteggio: float
) -> None:
    risultato = indice(ampiezza, n_profili)
    assert risultato.livello == livello
    assert risultato.punteggio == pytest.approx(punteggio)


def test_ogni_percentuale_ha_un_intervallo_che_contiene_il_valore() -> None:
    stima = stima_si_forse_no(_ripetizioni(200), seed=7)
    for parte in (stima.si, stima.forse, stima.no):
        assert 0 <= parte.min <= parte.valore <= parte.max <= 100
        assert parte.ampiezza > 0
    assert stima.si.valore + stima.forse.valore + stima.no.valore == pytest.approx(100)
    assert stima.n_profili == 200
    assert stima.ripetizioni == RIPETIZIONI


def test_il_valore_e_la_media_delle_ripetizioni() -> None:
    tutti_si = [[0.0, 0.0, 0.0, 0.5, 0.5]] * 50
    tutti_no = [[0.5, 0.5, 0.0, 0.0, 0.0]] * 50
    stima = stima_si_forse_no([tutti_si, tutti_si, tutti_no], seed=1)
    assert stima.si.valore == pytest.approx(200 / 3)
    assert stima.no.valore == pytest.approx(100 / 3)
    # le ripetizioni non sono d'accordo: l'intervallo copre tutto e l'affidabilità è bassa
    assert stima.si.min == 0
    assert stima.si.max == 100
    assert stima.affidabilita.livello == "bassa"


def test_stesso_seed_stesso_risultato() -> None:
    ripetizioni = _ripetizioni(80)
    assert stima_si_forse_no(ripetizioni, seed=3) == stima_si_forse_no(ripetizioni, seed=3)


def test_meno_profili_intervalli_piu_larghi_e_affidabilita_piu_bassa() -> None:
    molti = stima_si_forse_no(_ripetizioni(200), seed=5)
    pochi = stima_si_forse_no(_ripetizioni(15), seed=5)
    assert pochi.si.ampiezza > molti.si.ampiezza
    assert molti.affidabilita.livello == "alta"
    assert pochi.affidabilita.livello == "bassa"
    assert pochi.affidabilita.punteggio < molti.affidabilita.punteggio


def test_profili_tutti_uguali_danno_intervallo_nullo_e_affidabilita_alta() -> None:
    uguali = [[0.1, 0.1, 0.2, 0.3, 0.3]] * 200
    stima = stima_si_forse_no([uguali] * RIPETIZIONI, seed=9)
    assert stima.si.min == pytest.approx(stima.si.max)
    assert stima.affidabilita.livello == "alta"


def test_serve_almeno_un_profilo() -> None:
    with pytest.raises(ValueError):
        stima_si_forse_no([], seed=1)
    with pytest.raises(ValueError):
        stima_si_forse_no([[]], seed=1)


def test_collegamento_al_contratto_di_compreresti() -> None:
    stima = stima_si_forse_no(_ripetizioni(41), seed=11)
    risultato = si_forse_no_da_motore(stima)
    for percentuale, parte in (
        (risultato.si, stima.si),
        (risultato.forse, stima.forse),
        (risultato.no, stima.no),
    ):
        assert isinstance(percentuale, Percentuale)
        assert percentuale.valore == parte.valore
        assert percentuale.intervallo.min == parte.min
        assert percentuale.intervallo.max == parte.max
        assert percentuale.affidabilita.livello == stima.affidabilita.livello
        assert percentuale.affidabilita.punteggio == stima.affidabilita.punteggio
    assert risultato.si.affidabilita.livello == "media"  # 41 profili: mai più di media
