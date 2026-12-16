import pytest

from motore.frasi_ssr import SET_FRASI
from motore.ssr import (
    coseno,
    media_pmf,
    pmf_commento,
    pmf_da_similarita,
    voto_atteso,
)

ASSI = [[1.0 if i == j else 0.0 for j in range(5)] for i in range(5)]
"""5 frasi finte ortogonali: la frase del voto i è l'asse i."""


def test_coseno() -> None:
    assert coseno([1, 0], [1, 0]) == pytest.approx(1)
    assert coseno([1, 0], [0, 1]) == pytest.approx(0)
    assert coseno([1, 1], [2, 2]) == pytest.approx(1)


def test_coseno_rifiuta_vettori_non_validi() -> None:
    with pytest.raises(ValueError, match="stessa lunghezza"):
        coseno([1, 0], [1, 0, 0])
    with pytest.raises(ValueError, match="tutto zero"):
        coseno([0, 0], [1, 0])


def test_pmf_sottrae_il_minimo_e_normalizza() -> None:
    pmf = pmf_da_similarita([0.1, 0.2, 0.3, 0.4, 0.5])

    assert pmf == pytest.approx((0.0, 0.1, 0.2, 0.3, 0.4))
    assert sum(pmf) == pytest.approx(1)


def test_pmf_uniforme_se_le_similarita_sono_uguali() -> None:
    assert pmf_da_similarita([0.3] * 5) == pytest.approx((0.2,) * 5)


def test_epsilon_da_un_po_di_peso_al_voto_meno_simile() -> None:
    pmf = pmf_da_similarita([0.1, 0.2, 0.3, 0.4, 0.5], epsilon=0.1)

    assert pmf[0] > 0
    assert sum(pmf) == pytest.approx(1)


def test_temperatura_bassa_rende_la_distribuzione_piu_netta() -> None:
    normale = pmf_da_similarita([0.1, 0.2, 0.3, 0.4, 0.5])
    netta = pmf_da_similarita([0.1, 0.2, 0.3, 0.4, 0.5], temperatura=0.5)

    assert netta[4] > normale[4]
    assert sum(netta) == pytest.approx(1)


def test_pmf_rifiuta_input_non_validi() -> None:
    with pytest.raises(ValueError, match="5 similarità"):
        pmf_da_similarita([0.1, 0.2])
    with pytest.raises(ValueError, match="temperatura"):
        pmf_da_similarita([0.1] * 5, temperatura=0)


def test_commento_vicino_alla_frase_del_5_ha_voto_alto() -> None:
    commento = [0.0, 0.0, 0.1, 0.3, 1.0]

    pmf = pmf_commento(commento, [ASSI])

    assert pmf.index(max(pmf)) == 4
    assert voto_atteso(pmf) > 4


def test_media_sui_set() -> None:
    commento = [1.0, 0.0, 0.0, 0.0, 0.0]
    al_contrario = list(reversed(ASSI))

    pmf = pmf_commento(commento, [ASSI, al_contrario])

    assert pmf == pytest.approx(
        media_pmf([pmf_commento(commento, [s]) for s in (ASSI, al_contrario)])
    )
    assert pmf[0] == pytest.approx(pmf[4])


def test_voto_atteso() -> None:
    assert voto_atteso((0, 0, 1, 0, 0)) == pytest.approx(3)
    assert voto_atteso((0.5, 0, 0, 0, 0.5)) == pytest.approx(3)
    assert voto_atteso((0, 0, 0, 0, 1)) == pytest.approx(5)


def test_frasi_di_riferimento() -> None:
    assert set(SET_FRASI) == {"A", "B", "C"}
    for frasi in SET_FRASI.values():
        assert len(frasi) == 5
        assert len(set(frasi)) == 5
