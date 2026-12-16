"""Intervalli e indice di affidabilità v0 (MOT-04, regola nell'ADR 0006).

Senza dati reali la v0 misura solo la stabilità: quanto cambia il risultato se si
ripete la simulazione (3 seed) e se si pescano clienti diversi dallo stesso panel
(bootstrap sui profili). Non dice quanto il risultato è vicino alle persone vere:
quella è la calibrazione di VAL-03.

Ogni profilo arriva come distribuzione sui voti 1–5 (metodo SSR, ADR 0003).
"""

import math
import random
import statistics
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

LivelloAffidabilita = Literal["alta", "media", "bassa"]
Pmf = Sequence[float]
"""Probabilità dei voti 1–5 di un profilo: 5 numeri non negativi che sommano a 1."""

RIPETIZIONI = 3
CAMPIONI_BOOTSTRAP = 1000
QUANTILI = 40  # 39 tagli ogni 2,5%: il primo e l'ultimo danno l'intervallo al 95%

PROFILI_ALTA = 100
PROFILI_MEDIA = 30
TETTO_PROFILI_MEDIA = 6.0  # punteggio massimo con meno di PROFILI_ALTA profili
TETTO_PROFILI_BASSA = 3.0  # punteggio massimo con meno di PROFILI_MEDIA profili
SOGLIA_ALTA = 7.0  # punteggio 7 = intervallo più largo di 10 punti
SOGLIA_MEDIA = 4.0  # punteggio 4 = intervallo più largo di 20 punti

_TOLLERANZA_PMF = 1e-6

Quote = tuple[float, float, float]
"""Quota di sì, forse e no di un profilo, da 0 a 1."""


@dataclass(frozen=True)
class Stima:
    """Percentuale da 0 a 100 con il suo intervallo al 95%."""

    valore: float
    min: float
    max: float

    @property
    def ampiezza(self) -> float:
        return self.max - self.min


@dataclass(frozen=True)
class Indice:
    livello: LivelloAffidabilita
    punteggio: float


@dataclass(frozen=True)
class StimaSiForseNo:
    si: Stima
    forse: Stima
    no: Stima
    affidabilita: Indice
    n_profili: int
    ripetizioni: int


def seed_ripetizioni(seed: int) -> list[int]:
    """I seed delle 3 ripetizioni di una run: quello della run e i due successivi."""
    return [seed + i for i in range(RIPETIZIONI)]


def quote_profilo(pmf: Pmf) -> Quote:
    """Sì = voti 4 e 5, forse = 3, no = 1 e 2 (ADR 0003)."""
    if len(pmf) != 5:
        raise ValueError("la distribuzione di un profilo ha 5 voti")
    if any(p < 0 for p in pmf) or abs(sum(pmf) - 1) > _TOLLERANZA_PMF:
        raise ValueError("le probabilità di un profilo devono essere positive e sommare a 1")
    return (pmf[3] + pmf[4], pmf[2], pmf[0] + pmf[1])


def indice(ampiezza: float, n_profili: int) -> Indice:
    """Punteggio 0–10 dall'ampiezza (in punti), con un tetto se i profili sono pochi."""
    punteggio = math.floor(100 - 3 * ampiezza) / 10
    if n_profili < PROFILI_MEDIA:
        punteggio = min(punteggio, TETTO_PROFILI_BASSA)
    elif n_profili < PROFILI_ALTA:
        punteggio = min(punteggio, TETTO_PROFILI_MEDIA)
    punteggio = max(0.0, min(10.0, punteggio))
    return Indice(livello=_livello(punteggio), punteggio=punteggio)


def _livello(punteggio: float) -> LivelloAffidabilita:
    if punteggio >= SOGLIA_ALTA:
        return "alta"
    if punteggio >= SOGLIA_MEDIA:
        return "media"
    return "bassa"


def stima_si_forse_no(ripetizioni: Sequence[Sequence[Pmf]], seed: int) -> StimaSiForseNo:
    """Sì/forse/no con intervallo e affidabilità da una o più ripetizioni.

    `ripetizioni` ha una lista di distribuzioni per ogni seed (di solito 3). Il valore è
    la media delle ripetizioni; l'intervallo viene dal bootstrap: a ogni giro si sceglie
    una ripetizione a caso e si ripescano i suoi profili con reimmissione. `seed` rende
    il bootstrap riproducibile.
    """
    if not ripetizioni or any(not profili for profili in ripetizioni):
        raise ValueError("serve almeno una ripetizione con almeno un profilo")
    quote = [[quote_profilo(pmf) for pmf in profili] for profili in ripetizioni]
    valori = [statistics.fmean(_media(q)[i] for q in quote) for i in range(3)]
    campioni = _bootstrap(quote, random.Random(seed))
    si, forse, no = (_stima(valori[i], [c[i] for c in campioni]) for i in range(3))
    n_profili = min(len(q) for q in quote)
    ampiezza = max(si.ampiezza, forse.ampiezza, no.ampiezza)
    return StimaSiForseNo(
        si=si,
        forse=forse,
        no=no,
        affidabilita=indice(ampiezza, n_profili),
        n_profili=n_profili,
        ripetizioni=len(quote),
    )


def _media(quote: Sequence[Quote]) -> Quote:
    n = len(quote)
    return (
        sum(q[0] for q in quote) / n,
        sum(q[1] for q in quote) / n,
        sum(q[2] for q in quote) / n,
    )


def _bootstrap(quote: Sequence[Sequence[Quote]], rng: random.Random) -> list[Quote]:
    campioni: list[Quote] = []
    for _ in range(CAMPIONI_BOOTSTRAP):
        profili = quote[rng.randrange(len(quote))]
        campioni.append(_media(rng.choices(profili, k=len(profili))))
    return campioni


def _stima(valore: float, campioni: Sequence[float]) -> Stima:
    """Intervallo al 95% dai campioni, allargato se serve per contenere il valore."""
    tagli = statistics.quantiles(campioni, n=QUANTILI, method="inclusive")
    basso = min(tagli[0], valore)
    alto = max(tagli[-1], valore)
    return Stima(valore=_percento(valore), min=_percento(basso), max=_percento(alto))


def _percento(quota: float) -> float:
    """Da quota 0–1 a percentuale, senza uscire da 0–100 per gli arrotondamenti."""
    return max(0.0, min(100.0, 100 * quota))
