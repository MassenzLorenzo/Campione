from collections import Counter

import pytest

from motore.profili import FASCE_ETA, RIPARTIZIONI, Ripartizione, Target, genera_profili
from motore.target import PROFILI_PER_TEST, riepiloga

TARGETS = [
    Target(),
    Target(fasce_eta=frozenset({"25-34", "35-44"})),
    Target(sessi=frozenset({"F"}), ripartizioni=frozenset({"sud", "isole"})),
    Target(quinti_reddito=frozenset({4, 5})),
    Target(
        fasce_eta=frozenset({"75-79"}), ripartizioni=frozenset({"isole"}), sessi=frozenset({"M"})
    ),
]


@pytest.mark.parametrize("target", TARGETS)
def test_sempre_200_profili_dentro_il_target(target: Target) -> None:
    riepilogo = riepiloga(target)

    assert riepilogo.n_profili == PROFILI_PER_TEST
    assert sum(riepilogo.per_eta.values()) == PROFILI_PER_TEST
    assert sum(riepilogo.per_ripartizione.values()) == PROFILI_PER_TEST


@pytest.mark.parametrize("target", TARGETS)
def test_stessi_conteggi_dei_profili_generati(target: Target) -> None:
    riepilogo = riepiloga(target)
    profili = genera_profili(PROFILI_PER_TEST, seed=11, target=target)

    per_eta = Counter(p.fascia_eta for p in profili)
    per_ripartizione = Counter(p.ripartizione for p in profili)
    assert {f: n for f, n in riepilogo.per_eta.items() if n} == dict(per_eta)
    assert {r: n for r, n in riepilogo.per_ripartizione.items() if n} == dict(per_ripartizione)


def test_mostra_solo_le_fasce_e_le_aree_scelte_in_ordine() -> None:
    riepilogo = riepiloga(
        Target(fasce_eta=frozenset({"45-54", "25-34"}), ripartizioni=frozenset({"sud", "centro"}))
    )

    assert list(riepilogo.per_eta) == ["25-34", "45-54"]
    assert list(riepilogo.per_ripartizione) == ["centro", "sud"]


def test_senza_filtri_tutte_le_fasce_e_tutta_italia() -> None:
    riepilogo = riepiloga(Target())

    assert list(riepilogo.per_eta) == list(FASCE_ETA)
    assert list(riepilogo.per_ripartizione) == list(RIPARTIZIONI)
    assert riepilogo.quota_italiani == pytest.approx(100)


def test_quota_degli_italiani_nel_target() -> None:
    donne = riepiloga(Target(sessi=frozenset({"F"})))
    uomini = riepiloga(Target(sessi=frozenset({"M"})))
    tutti = riepiloga(Target())

    assert donne.quota_italiani + uomini.quota_italiani == pytest.approx(100)
    assert donne.persone + uomini.persone == pytest.approx(tutti.persone, abs=1)
    assert 0 < riepiloga(TARGETS[-1]).quota_italiani < 1


def test_quinti_di_reddito_pesano_in_modo_diverso_per_ripartizione() -> None:
    # Nelle Isole le famiglie nel quinto più basso sono una quota più alta che nel Nord-est.
    def quota_primo_quinto(ripartizione: Ripartizione) -> float:
        area = frozenset({ripartizione})
        con_reddito = riepiloga(Target(ripartizioni=area, quinti_reddito=frozenset({1})))
        return con_reddito.quota_italiani / riepiloga(Target(ripartizioni=area)).quota_italiani

    assert quota_primo_quinto("isole") > quota_primo_quinto("nord-est")


def test_tutti_i_quinti_equivalgono_a_nessun_filtro() -> None:
    assert riepiloga(Target(quinti_reddito=frozenset({1, 2, 3, 4, 5}))) == riepiloga(Target())


def test_i_profili_generati_rispettano_il_filtro_sul_reddito() -> None:
    profili = genera_profili(100, seed=7, target=Target(quinti_reddito=frozenset({4, 5})))

    assert {p.quinto_reddito for p in profili} <= {4, 5}


def test_target_vuoto_da_errore() -> None:
    with pytest.raises(ValueError, match="nessuna persona"):
        riepiloga(Target(quinti_reddito=frozenset()))
