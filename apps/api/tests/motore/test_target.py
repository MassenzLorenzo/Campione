import pytest

from motore.profili import FASCE_ETA, RIPARTIZIONI, Ripartizione, Target, genera_profili
from motore.target import PANEL_ITALIA, PROFILI_MINIMI, riepiloga


def test_senza_filtri_tutto_il_panel() -> None:
    riepilogo = riepiloga(Target())

    assert riepilogo.n_profili == PANEL_ITALIA
    assert list(riepilogo.per_eta) == list(FASCE_ETA)
    assert list(riepilogo.per_ripartizione) == list(RIPARTIZIONI)
    assert sum(riepilogo.per_eta.values()) == PANEL_ITALIA
    assert sum(riepilogo.per_ripartizione.values()) == PANEL_ITALIA
    assert not riepilogo.troppo_stretto


def test_un_filtro_riduce_i_profili_e_mostra_solo_le_fasce_scelte() -> None:
    target = Target(fasce_eta=frozenset({"45-54", "25-34"}))

    riepilogo = riepiloga(target)

    assert 0 < riepilogo.n_profili < PANEL_ITALIA
    assert list(riepilogo.per_eta) == ["25-34", "45-54"]
    assert sum(riepilogo.per_eta.values()) == riepilogo.n_profili
    assert sum(riepilogo.per_ripartizione.values()) == riepilogo.n_profili


def test_i_profili_sono_proporzionali_alla_popolazione() -> None:
    donne = riepiloga(Target(sessi=frozenset({"F"}))).n_profili
    uomini = riepiloga(Target(sessi=frozenset({"M"}))).n_profili

    assert donne + uomini == pytest.approx(PANEL_ITALIA, abs=1)


def test_target_stretto_sotto_il_minimo() -> None:
    target = Target(
        fasce_eta=frozenset({"75-79"}), ripartizioni=frozenset({"isole"}), sessi=frozenset({"M"})
    )

    riepilogo = riepiloga(target)

    assert 1 <= riepilogo.n_profili < PROFILI_MINIMI
    assert riepilogo.troppo_stretto


def test_quinti_di_reddito_pesano_in_modo_diverso_per_ripartizione() -> None:
    # Nelle Isole le famiglie nel quinto più basso sono una quota più alta che nel Nord-est.
    def quota_primo_quinto(ripartizione: Ripartizione) -> float:
        solo_area = Target(ripartizioni=frozenset({ripartizione}))
        con_reddito = Target(
            ripartizioni=frozenset({ripartizione}),
            quinti_reddito=frozenset({1}),
        )
        return (
            riepiloga(con_reddito, panel=10_000).n_profili
            / riepiloga(solo_area, panel=10_000).n_profili
        )

    assert quota_primo_quinto("isole") > quota_primo_quinto("nord-est")


def test_tutti_i_quinti_equivalgono_a_nessun_filtro() -> None:
    assert riepiloga(Target(quinti_reddito=frozenset({1, 2, 3, 4, 5}))) == riepiloga(Target())


def test_i_profili_generati_rispettano_il_filtro_sul_reddito() -> None:
    profili = genera_profili(100, seed=7, target=Target(quinti_reddito=frozenset({4, 5})))

    assert {p.quinto_reddito for p in profili} <= {4, 5}


def test_target_vuoto_da_errore() -> None:
    with pytest.raises(ValueError, match="nessuna persona"):
        riepiloga(Target(quinti_reddito=frozenset()))
