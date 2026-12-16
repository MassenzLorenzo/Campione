"""Panel di clienti simulati italiani costruito sui dati Istat (DAT-01).

Le distribuzioni stanno in `data/istat/` (vedi FONTE.md per fonte, anno e approssimazioni).
Il campione è stratificato per ripartizione e fascia d'età: le quote del campione
coincidono con quelle Istat a meno dell'arrotondamento a numeri interi. Sesso ed età
esatta si estraggono dentro ogni strato, la posizione in famiglia dipende da
ripartizione, sesso e fascia d'età, il reddito solo dalla ripartizione.
Tutta la casualità passa da un `random.Random(seed)`: stesso seed, stessi profili.
"""

import csv
import math
import random
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Literal, get_args

Ripartizione = Literal["nord-ovest", "nord-est", "centro", "sud", "isole"]
Sesso = Literal["F", "M"]
FasciaEta = Literal["18-24", "25-34", "35-44", "45-54", "55-64", "65-74", "75-79"]
Posizione = Literal[
    "solo",
    "coppia_senza_figli",
    "coppia_con_figli",
    "genitore_solo",
    "figlio",
    "altri_familiari",
    "con_altre_persone",
]

RIPARTIZIONI: tuple[Ripartizione, ...] = get_args(Ripartizione)
SESSI: tuple[Sesso, ...] = get_args(Sesso)
FASCE_ETA: tuple[FasciaEta, ...] = get_args(FasciaEta)
POSIZIONI: tuple[Posizione, ...] = get_args(Posizione)
QUINTI: tuple[int, ...] = (1, 2, 3, 4, 5)

CARTELLA_DATI = Path(__file__).resolve().parent.parent / "data" / "istat"

Strato = tuple[Ripartizione, FasciaEta]


@dataclass(frozen=True)
class Profilo:
    id: int
    eta: int
    fascia_eta: FasciaEta
    sesso: Sesso
    ripartizione: Ripartizione
    quinto_reddito: int
    posizione: Posizione


@dataclass(frozen=True)
class Target:
    """Filtro sul panel. None vuol dire nessun filtro su quella variabile."""

    fasce_eta: frozenset[FasciaEta] | None = None
    ripartizioni: frozenset[Ripartizione] | None = None
    sessi: frozenset[Sesso] | None = None
    quinti_reddito: frozenset[int] | None = None

    def include(self, ripartizione: Ripartizione, fascia: FasciaEta, sesso: Sesso) -> bool:
        return (
            (self.ripartizioni is None or ripartizione in self.ripartizioni)
            and (self.fasce_eta is None or fascia in self.fasce_eta)
            and (self.sessi is None or sesso in self.sessi)
        )


@dataclass(frozen=True)
class Distribuzioni:
    popolazione: dict[tuple[Ripartizione, Sesso, int], int]
    famiglie: dict[tuple[Ripartizione, Sesso, FasciaEta], dict[Posizione, int]]
    reddito: dict[Ripartizione, dict[int, float]]


def fascia_di(eta: int) -> FasciaEta:
    for fascia in FASCE_ETA:
        minimo, massimo = (int(x) for x in fascia.split("-"))
        if minimo <= eta <= massimo:
            return fascia
    raise ValueError(f"L'età {eta} è fuori dalle fasce dei profili (18-79 anni).")


def _leggi_csv(percorso: Path) -> list[dict[str, str]]:
    with percorso.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _ripartizione(valore: str) -> Ripartizione:
    for r in RIPARTIZIONI:
        if r == valore:
            return r
    raise ValueError(f"Ripartizione sconosciuta nei dati: {valore}")


def _sesso(valore: str) -> Sesso:
    for s in SESSI:
        if s == valore:
            return s
    raise ValueError(f"Sesso sconosciuto nei dati: {valore}")


def _fascia(valore: str) -> FasciaEta:
    for f in FASCE_ETA:
        if f == valore:
            return f
    raise ValueError(f"Fascia d'età sconosciuta nei dati: {valore}")


def _posizione(valore: str) -> Posizione:
    for p in POSIZIONI:
        if p == valore:
            return p
    raise ValueError(f"Posizione in famiglia sconosciuta nei dati: {valore}")


@cache
def carica_distribuzioni(cartella: Path = CARTELLA_DATI) -> Distribuzioni:
    popolazione = {
        (_ripartizione(r["ripartizione"]), _sesso(r["sesso"]), int(r["eta"])): int(r["persone"])
        for r in _leggi_csv(cartella / "popolazione.csv")
    }
    famiglie: dict[tuple[Ripartizione, Sesso, FasciaEta], dict[Posizione, int]] = defaultdict(dict)
    for r in _leggi_csv(cartella / "famiglie.csv"):
        chiave = (_ripartizione(r["ripartizione"]), _sesso(r["sesso"]), _fascia(r["fascia_eta"]))
        famiglie[chiave][_posizione(r["posizione"])] = int(r["persone"])
    reddito: dict[Ripartizione, dict[int, float]] = defaultdict(dict)
    for r in _leggi_csv(cartella / "reddito.csv"):
        reddito[_ripartizione(r["ripartizione"])][int(r["quinto"])] = float(r["quota"])
    return Distribuzioni(popolazione, dict(famiglie), dict(reddito))


def _reddito_nel_target(
    distribuzioni: Distribuzioni, ripartizione: Ripartizione, filtro: Target
) -> dict[int, float]:
    """Quote dei quinti di reddito della ripartizione, solo quelli dentro il target."""
    quote = distribuzioni.reddito[ripartizione]
    if filtro.quinti_reddito is None:
        return quote
    return {q: v for q, v in quote.items() if q in filtro.quinti_reddito}


def pesi_strati(distribuzioni: Distribuzioni, target: Target | None = None) -> dict[Strato, float]:
    """Popolazione Istat di ogni strato (ripartizione, fascia d'età) dentro il target.

    Il reddito dipende solo dalla ripartizione (FONTE.md): filtrare i quinti moltiplica
    la popolazione della ripartizione per la quota di famiglie nei quinti scelti.
    """
    filtro = target or Target()
    pesi: dict[Strato, float] = defaultdict(float)
    for (ripartizione, sesso, eta), persone in distribuzioni.popolazione.items():
        fascia = fascia_di(eta)
        if filtro.include(ripartizione, fascia, sesso):
            pesi[(ripartizione, fascia)] += persone
    for strato in pesi:
        tutte = distribuzioni.reddito[strato[0]]
        scelte = _reddito_nel_target(distribuzioni, strato[0], filtro)
        pesi[strato] *= sum(scelte.values()) / sum(tutte.values())
    return {strato: peso for strato, peso in pesi.items() if peso > 0}


def _arrotonda_resti(quote: dict[str, float], totale: int) -> dict[str, int]:
    """Arrotonda quote che sommano a `totale` a interi con lo stesso totale (resti più grandi)."""
    interi = {k: math.floor(v) for k, v in quote.items()}
    mancanti = totale - sum(interi.values())
    per_resto = sorted(quote, key=lambda k: (-(quote[k] - interi[k]), k))
    for k in per_resto[:mancanti]:
        interi[k] += 1
    return interi


def alloca(pesi: Mapping[Strato, float], n: int) -> dict[Strato, int]:
    """Quanti profili per strato, con i margini per ripartizione e per fascia d'età
    uguali alle quote Istat arrotondate (errore sotto 1 profilo per margine)."""
    totale = sum(pesi.values())
    attesi = {s: n * p / totale for s, p in pesi.items()}
    righe = _arrotonda_resti(_somma_per(attesi, 0), n)
    colonne = _arrotonda_resti(_somma_per(attesi, 1), n)
    celle = {s: math.floor(v) for s, v in attesi.items()}
    for _ in range(n - sum(celle.values())):
        dati_righe = _somma_celle(celle, 0)
        dati_colonne = _somma_celle(celle, 1)
        candidate = [
            s
            for s in celle
            if dati_righe.get(s[0], 0) < righe[s[0]] and dati_colonne.get(s[1], 0) < colonne[s[1]]
        ]
        scelta = max(candidate, key=lambda s: (attesi[s] - celle[s], s))
        celle[scelta] += 1
    return celle


def _somma_per(valori: dict[Strato, float], indice: int) -> dict[str, float]:
    somme: dict[str, float] = defaultdict(float)
    for strato, v in valori.items():
        somme[strato[indice]] += v
    return dict(somme)


def _somma_celle(celle: dict[Strato, int], indice: int) -> dict[str, int]:
    somme: dict[str, int] = defaultdict(int)
    for strato, v in celle.items():
        somme[strato[indice]] += v
    return dict(somme)


def _estrai[T](rng: random.Random, pesi: dict[T, float] | dict[T, int]) -> T:
    chiavi = list(pesi)
    return rng.choices(chiavi, weights=[float(pesi[k]) for k in chiavi], k=1)[0]


def _crea_profilo(
    rng: random.Random,
    strato: Strato,
    distribuzioni: Distribuzioni,
    filtro: Target,
) -> Profilo:
    ripartizione, fascia = strato
    persone = {
        (sesso, eta): p
        for (r, sesso, eta), p in distribuzioni.popolazione.items()
        if r == ripartizione and fascia_di(eta) == fascia and filtro.include(r, fascia, sesso)
    }
    sesso, eta = _estrai(rng, persone)
    posizione = _estrai(rng, distribuzioni.famiglie[(ripartizione, sesso, fascia)])
    quinto = _estrai(rng, _reddito_nel_target(distribuzioni, ripartizione, filtro))
    return Profilo(0, eta, fascia, sesso, ripartizione, quinto, posizione)


def genera_profili(
    n: int,
    seed: int,
    target: Target | None = None,
    *,
    distribuzioni: Distribuzioni | None = None,
) -> list[Profilo]:
    """Genera n profili italiani di 18-79 anni, riproducibili con lo stesso seed."""
    if n < 1:
        raise ValueError("Il numero di profili deve essere almeno 1.")
    dati = distribuzioni or carica_distribuzioni()
    filtro = target or Target()
    pesi = pesi_strati(dati, filtro)
    if not pesi:
        raise ValueError("Il target scelto non contiene nessuna persona.")
    rng = random.Random(seed)
    profili = [
        _crea_profilo(rng, strato, dati, filtro)
        for strato, quanti in sorted(alloca(pesi, n).items())
        for _ in range(quanti)
    ]
    rng.shuffle(profili)
    return [
        Profilo(i, p.eta, p.fascia_eta, p.sesso, p.ripartizione, p.quinto_reddito, p.posizione)
        for i, p in enumerate(profili, start=1)
    ]


_DOVE: dict[Ripartizione, str] = {
    "nord-ovest": "nel Nord-ovest (Piemonte, Valle d'Aosta, Liguria o Lombardia)",
    "nord-est": "nel Nord-est (Trentino-Alto Adige, Veneto, Friuli Venezia Giulia "
    "o Emilia-Romagna)",
    "centro": "al Centro (Toscana, Umbria, Marche o Lazio)",
    "sud": "al Sud (Abruzzo, Molise, Campania, Puglia, Basilicata o Calabria)",
    "isole": "nelle Isole (Sicilia o Sardegna)",
}

_REDDITO: dict[int, str] = {
    1: "basso",
    2: "medio-basso",
    3: "nella media",
    4: "medio-alto",
    5: "alto",
}


def _con_chi(posizione: Posizione, sesso: Sesso) -> str:
    solo = "sola" if sesso == "F" else "solo"
    frasi: dict[Posizione, str] = {
        "solo": f"Vivo da {solo}.",
        "coppia_senza_figli": "Vivo con il mio partner, senza figli in casa.",
        "coppia_con_figli": "Vivo con il mio partner e i nostri figli.",
        "genitore_solo": f"Vivo da {solo} con i miei figli.",
        "figlio": "Vivo ancora con i miei genitori.",
        "altri_familiari": "Vivo in famiglia insieme ad altri parenti.",
        "con_altre_persone": "Vivo con altre persone, ma non in coppia e senza figli.",
    }
    return frasi[posizione]


def descrivi(profilo: Profilo) -> str:
    """Breve presentazione in prima persona, da usare nel prompt del cliente simulato."""
    chi = "una donna" if profilo.sesso == "F" else "un uomo"
    return (
        f"Sono {chi} di {profilo.eta} anni e vivo {_DOVE[profilo.ripartizione]}. "
        f"{_con_chi(profilo.posizione, profilo.sesso)} "
        f"Il reddito della mia famiglia è {_REDDITO[profilo.quinto_reddito]} "
        "rispetto alle altre famiglie italiane."
    )
