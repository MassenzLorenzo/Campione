from collections import Counter, defaultdict

import pytest

from motore.profili import (
    FASCE_ETA,
    RIPARTIZIONI,
    Profilo,
    Target,
    alloca,
    carica_distribuzioni,
    descrivi,
    fascia_di,
    genera_profili,
    pesi_strati,
)

TOLLERANZA_PUNTI = 3.0


def _quote_istat(indice: int, target: Target | None = None) -> dict[str, float]:
    pesi = pesi_strati(carica_distribuzioni(), target)
    totale = sum(pesi.values())
    quote: defaultdict[str, float] = defaultdict(float)
    for strato, persone in pesi.items():
        quote[strato[indice]] += persone
    return {k: 100 * v / totale for k, v in quote.items()}


def _quote_campione(valori: list[str]) -> dict[str, float]:
    conteggi = Counter(valori)
    return {k: 100 * v / len(valori) for k, v in conteggi.items()}


def _scarto_massimo(campione: dict[str, float], istat: dict[str, float]) -> float:
    return max(abs(campione.get(k, 0.0) - v) for k, v in istat.items())


def test_stesso_seed_stessi_profili() -> None:
    assert genera_profili(100, seed=42) == genera_profili(100, seed=42)


def test_seed_diversi_profili_diversi() -> None:
    assert genera_profili(100, seed=1) != genera_profili(100, seed=2)


@pytest.mark.parametrize("n", [100, 200])
@pytest.mark.parametrize("seed", [0, 7, 2026])
def test_quote_eta_e_area_entro_3_punti_da_istat(n: int, seed: int) -> None:
    profili = genera_profili(n, seed=seed)

    scarto_eta = _scarto_massimo(_quote_campione([p.fascia_eta for p in profili]), _quote_istat(1))
    scarto_area = _scarto_massimo(
        _quote_campione([p.ripartizione for p in profili]), _quote_istat(0)
    )

    assert len(profili) == n
    assert scarto_eta <= TOLLERANZA_PUNTI
    assert scarto_area <= TOLLERANZA_PUNTI


def test_quote_entro_3_punti_anche_con_un_target() -> None:
    target = Target(fasce_eta=frozenset({"25-34", "35-44"}), ripartizioni=frozenset({"sud"}))
    profili = genera_profili(100, seed=3, target=target)

    scarto_eta = _scarto_massimo(
        _quote_campione([p.fascia_eta for p in profili]), _quote_istat(1, target)
    )

    assert scarto_eta <= TOLLERANZA_PUNTI


def test_target_restituisce_solo_profili_del_target() -> None:
    target = Target(
        fasce_eta=frozenset({"18-24", "25-34"}),
        ripartizioni=frozenset({"nord-ovest", "isole"}),
        sessi=frozenset({"F"}),
    )

    profili = genera_profili(50, seed=5, target=target)

    assert {p.fascia_eta for p in profili} <= {"18-24", "25-34"}
    assert {p.ripartizione for p in profili} <= {"nord-ovest", "isole"}
    assert {p.sesso for p in profili} == {"F"}


def test_profili_coerenti() -> None:
    profili = genera_profili(200, seed=11)

    assert [p.id for p in profili] == list(range(1, 201))
    for p in profili:
        assert 18 <= p.eta <= 79
        assert p.fascia_eta == fascia_di(p.eta)
        assert 1 <= p.quinto_reddito <= 5


def test_il_reddito_segue_la_ripartizione() -> None:
    profili = genera_profili(2000, seed=1)
    sud = [p for p in profili if p.ripartizione in {"sud", "isole"}]
    nord = [p for p in profili if p.ripartizione in {"nord-ovest", "nord-est"}]

    def quota_quinto_basso(gruppo: list[Profilo]) -> float:
        return sum(p.quinto_reddito == 1 for p in gruppo) / len(gruppo)

    # Istat 2024: circa 34% delle famiglie del Sud nel primo quinto, circa 12% al Nord.
    assert quota_quinto_basso(sud) > quota_quinto_basso(nord) + 0.1


def test_alloca_rispetta_i_margini_arrotondati() -> None:
    pesi = pesi_strati(carica_distribuzioni())
    celle = alloca(pesi, 100)

    assert sum(celle.values()) == 100
    for indice in (0, 1):
        quote = _quote_istat(indice)
        margini = Counter[str]()
        for strato, quanti in celle.items():
            margini[strato[indice]] += quanti
        for chiave, quota in quote.items():
            assert abs(margini[chiave] - quota) < 1


def test_errore_se_n_non_valido() -> None:
    with pytest.raises(ValueError, match="almeno 1"):
        genera_profili(0, seed=1)


def test_errore_se_eta_fuori_fascia() -> None:
    with pytest.raises(ValueError, match="fuori dalle fasce"):
        fascia_di(85)


def test_descrivi_in_prima_persona() -> None:
    profilo = Profilo(
        id=1,
        eta=34,
        fascia_eta="25-34",
        sesso="F",
        ripartizione="nord-est",
        quinto_reddito=2,
        posizione="solo",
    )

    testo = descrivi(profilo)

    assert testo.startswith("Sono una donna di 34 anni")
    assert "Nord-est" in testo
    assert "Vivo da sola." in testo
    assert "medio-basso" in testo


def test_ogni_profilo_ha_una_descrizione() -> None:
    for p in genera_profili(100, seed=9):
        assert descrivi(p).startswith("Sono ")


def test_dati_istat_completi() -> None:
    dati = carica_distribuzioni()

    assert len(dati.popolazione) == len(RIPARTIZIONI) * 2 * (79 - 18 + 1)
    assert len(dati.famiglie) == len(RIPARTIZIONI) * 2 * len(FASCE_ETA)
    for quote in dati.reddito.values():
        assert sum(quote.values()) == pytest.approx(100, abs=0.5)
