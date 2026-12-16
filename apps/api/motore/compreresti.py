"""Motore "Lo compreresti?" (MOT-02): commento scritto → voto 1–5 → sì / forse / no.

Ogni cliente simulato scrive un commento sul prodotto; il metodo SSR (motore/ssr.py,
ADR 0003) lo trasforma in una distribuzione sui voti 1–5. Sì = P(4)+P(5), forse = P(3),
no = P(1)+P(2), sommando le probabilità di tutti i clienti (motore/affidabilita.py).

Le quote qui sono "grezze": i clienti simulati sono più ottimisti delle persone vere.
Intervalli e affidabilità li aggiunge MOT-04 (motore/affidabilita.py) a partire dalle
distribuzioni dei singoli clienti.
"""

from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

from motore.affidabilita import quote_profilo
from motore.profili import FASCE_ETA, FasciaEta, Profilo
from motore.ssr import Pmf, media_pmf

Classe = Literal["si", "forse", "no"]

AVVISO_OTTIMISMO = (
    "I clienti simulati sono più ottimisti delle persone vere ed esagerano le differenze "
    "tra gruppi: queste percentuali sono una prima stima, non una previsione di vendita."
)


@dataclass(frozen=True)
class RispostaCliente:
    profilo: Profilo
    commento: str
    distribuzione: Pmf
    classe: Classe


@dataclass(frozen=True)
class QuoteSiForseNo:
    """Quote tra 0 e 1 che sommano a 1."""

    si: float
    forse: float
    no: float
    n_risposte: int


def classe(distribuzione: Pmf) -> Classe:
    """La risposta più probabile del cliente. A parità vince "forse", poi "no"."""
    si, forse, no = quote_profilo(distribuzione)
    if forse >= si and forse >= no:
        return "forse"
    return "no" if no >= si else "si"


def quote(risposte: Sequence[RispostaCliente]) -> QuoteSiForseNo:
    """Somma delle probabilità di tutti i clienti, non conteggio delle classi (ADR 0003)."""
    if not risposte:
        raise ValueError("servono risposte per calcolare le quote")
    n = len(risposte)
    tre = [quote_profilo(r.distribuzione) for r in risposte]
    return QuoteSiForseNo(
        si=sum(q[0] for q in tre) / n,
        forse=sum(q[1] for q in tre) / n,
        no=sum(q[2] for q in tre) / n,
        n_risposte=n,
    )


def quote_per_fascia(risposte: Sequence[RispostaCliente]) -> dict[FasciaEta, QuoteSiForseNo]:
    """Quote per fascia d'età, nell'ordine delle fasce, solo per le fasce presenti."""
    gruppi: dict[FasciaEta, list[RispostaCliente]] = defaultdict(list)
    for r in risposte:
        gruppi[r.profilo.fascia_eta].append(r)
    return {f: quote(gruppi[f]) for f in FASCE_ETA if f in gruppi}


def distribuzione_media(risposte: Sequence[RispostaCliente]) -> Pmf:
    if not risposte:
        raise ValueError("servono risposte per calcolare la distribuzione")
    return media_pmf([r.distribuzione for r in risposte])
