"""Step 2 · Quanti clienti simulati entrano nel target e come sono distribuiti (S2-01).

Il panel di riferimento è l'Italia 18-79 anni rappresentata da PANEL_ITALIA profili.
Un target è un filtro su quel panel: i profili del test sono la parte del panel che ci
rientra, in proporzione alla popolazione Istat del target, e sono distribuiti per età e
ripartizione con gli stessi pesi Istat (motore/profili.py).
"""

from collections import Counter
from dataclasses import dataclass

from motore.profili import (
    FASCE_ETA,
    RIPARTIZIONI,
    Distribuzioni,
    FasciaEta,
    Ripartizione,
    Target,
    alloca,
    carica_distribuzioni,
    pesi_strati,
)

PANEL_ITALIA = 200
"""Profili che rappresentano tutta l'Italia 18-79 anni (DAT-01: 100 o 200)."""

PROFILI_MINIMI = 50
"""Sotto questo numero di profili i risultati sono poco affidabili (issue S2-01)."""


@dataclass(frozen=True)
class RiepilogoTarget:
    n_profili: int
    per_eta: dict[FasciaEta, int]
    per_ripartizione: dict[Ripartizione, int]

    @property
    def troppo_stretto(self) -> bool:
        return self.n_profili < PROFILI_MINIMI


def riepiloga(
    target: Target,
    panel: int = PANEL_ITALIA,
    distribuzioni: Distribuzioni | None = None,
) -> RiepilogoTarget:
    """Profili del panel che rientrano nel target, totale e per fascia d'età e ripartizione."""
    dati = distribuzioni or carica_distribuzioni()
    pesi = pesi_strati(dati, target)
    if not pesi:
        raise ValueError("Il target scelto non contiene nessuna persona.")
    quota = sum(pesi.values()) / sum(pesi_strati(dati).values())
    n_profili = max(1, round(panel * quota))
    celle = alloca(pesi, n_profili)

    per_eta: Counter[FasciaEta] = Counter()
    per_ripartizione: Counter[Ripartizione] = Counter()
    for (ripartizione, fascia), quanti in celle.items():
        per_eta[fascia] += quanti
        per_ripartizione[ripartizione] += quanti

    fasce = sorted(target.fasce_eta or FASCE_ETA, key=FASCE_ETA.index)
    ripartizioni = sorted(target.ripartizioni or RIPARTIZIONI, key=RIPARTIZIONI.index)
    return RiepilogoTarget(
        n_profili=n_profili,
        per_eta={f: per_eta[f] for f in fasce},
        per_ripartizione={r: per_ripartizione[r] for r in ripartizioni},
    )
