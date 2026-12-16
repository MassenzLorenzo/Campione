"""Step 2 · Come si distribuiscono i clienti simulati dentro il target (S2-01).

Ogni test simula sempre PROFILI_PER_TEST profili presi *dentro* il target, con le
proporzioni Istat del target per età e ripartizione: precisione e costo sono gli stessi
per ogni test, qualunque sia il target (decisione di Lorenzo nella review di S2-01).
I conteggi coincidono con quelli di `genera_profili(PROFILI_PER_TEST, seed, target)`.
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

PROFILI_PER_TEST = 200
"""Clienti simulati per ogni test (DAT-01 prevedeva 100 o 200)."""


@dataclass(frozen=True)
class RiepilogoTarget:
    n_profili: int
    per_eta: dict[FasciaEta, int]
    per_ripartizione: dict[Ripartizione, int]
    persone: int
    """Persone di 18-79 anni in Italia che rientrano nel target (Istat)."""
    quota_italiani: float
    """Percentuale degli italiani di 18-79 anni che rientra nel target (Istat), da 0 a 100."""


def riepiloga(
    target: Target,
    n_profili: int = PROFILI_PER_TEST,
    distribuzioni: Distribuzioni | None = None,
) -> RiepilogoTarget:
    """Profili del test per fascia d'età e ripartizione, e quanta Italia rappresenta il target."""
    dati = distribuzioni or carica_distribuzioni()
    pesi = pesi_strati(dati, target)
    if not pesi:
        raise ValueError("Il target scelto non contiene nessuna persona.")
    persone = sum(pesi.values())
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
        persone=round(persone),
        quota_italiani=100 * persone / sum(pesi_strati(dati).values()),
    )
