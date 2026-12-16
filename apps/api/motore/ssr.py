"""Metodo SSR: da un commento scritto a una distribuzione sui voti 1–5 (ADR 0003).

Riscritto da Maier et al., "LLMs Reproduce Human Purchase Intent via Semantic Similarity
Elicitation of Likert Ratings" (PyMC Labs, arXiv:2510.08338, appendice A.4.3, eq. 7–9) e dal
repo pymc-labs/semantic-similarity-rating, come nel notebook notebooks/ssr_italiano.ipynb.

Per ogni set di 5 frasi di riferimento (da "sicuramente no" a "sicuramente sì"):
1. similarità coseno tra il commento e ciascuna frase;
2. si sottrae la similarità minima (più `epsilon` su quella minima) e si normalizza;
3. facoltativo: temperatura `T`, p ** (1 / T) rinormalizzato.
La distribuzione finale è la media sui set. Il paper usa epsilon = 0 e T = 1.
"""

import math
from collections.abc import Sequence

Vettore = Sequence[float]
Pmf = tuple[float, float, float, float, float]

VOTI = 5


def coseno(a: Vettore, b: Vettore) -> float:
    if len(a) != len(b):
        raise ValueError("i due vettori devono avere la stessa lunghezza")
    norma = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    if norma == 0:
        raise ValueError("un vettore di embedding non può essere tutto zero")
    return sum(x * y for x, y in zip(a, b, strict=True)) / norma


def _come_pmf(valori: Sequence[float]) -> Pmf:
    if len(valori) != VOTI:
        raise ValueError(f"servono {VOTI} valori, uno per voto")
    totale = sum(valori)
    if totale <= 0:
        return (0.2, 0.2, 0.2, 0.2, 0.2)
    a, b, c, d, e = (v / totale for v in valori)
    return (a, b, c, d, e)


def pmf_da_similarita(
    similarita: Sequence[float], epsilon: float = 0.0, temperatura: float = 1.0
) -> Pmf:
    """Eq. 8–9 del paper. Se tutte le similarità sono uguali la distribuzione è uniforme."""
    if len(similarita) != VOTI:
        raise ValueError(f"servono {VOTI} similarità, una per frase di riferimento")
    if temperatura <= 0:
        raise ValueError("la temperatura deve essere maggiore di zero")
    minimo = min(similarita)
    indice_minimo = similarita.index(minimo)
    numeratore = [
        s - minimo + (epsilon if i == indice_minimo else 0.0) for i, s in enumerate(similarita)
    ]
    pmf = _come_pmf(numeratore)
    if temperatura != 1.0:
        pmf = _come_pmf([p ** (1 / temperatura) for p in pmf])
    return pmf


def media_pmf(distribuzioni: Sequence[Pmf]) -> Pmf:
    if not distribuzioni:
        raise ValueError("serve almeno una distribuzione")
    n = len(distribuzioni)
    return _come_pmf([sum(p[i] for p in distribuzioni) / n for i in range(VOTI)])


def pmf_commento(
    commento: Vettore,
    set_frasi: Sequence[Sequence[Vettore]],
    epsilon: float = 0.0,
    temperatura: float = 1.0,
) -> Pmf:
    """Distribuzione 1–5 di un commento: media delle distribuzioni ottenute con ogni set."""
    if not set_frasi:
        raise ValueError("serve almeno un set di frasi di riferimento")
    return media_pmf(
        [
            pmf_da_similarita([coseno(commento, f) for f in frasi], epsilon, temperatura)
            for frasi in set_frasi
        ]
    )


def voto_atteso(pmf: Pmf) -> float:
    """Voto medio atteso, da 1 a 5."""
    return sum((i + 1) * p for i, p in enumerate(pmf))
