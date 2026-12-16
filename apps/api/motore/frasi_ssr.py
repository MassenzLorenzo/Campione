"""Frasi di riferimento italiane per il metodo SSR (ADR 0003).

Tre set di 5 frasi, dal voto 1 ("sicuramente no") al voto 5 ("sicuramente sì"), scritti da
zero perché il paper non pubblica i suoi. Sono gli stessi del notebook
notebooks/ssr_italiano.ipynb e sono una prima versione: si rivedono con i commenti veri
raccolti in VAL-01/VAL-02. Se cambiano, aggiornare VERSIONE_FRASI.
"""

VERSIONE_FRASI = "it-v1"

SET_FRASI: dict[str, tuple[str, str, str, str, str]] = {
    "A": (
        "Sicuramente non lo comprerei.",
        "Probabilmente non lo comprerei.",
        "Non so se lo comprerei oppure no.",
        "Probabilmente lo comprerei.",
        "Sicuramente lo comprerei.",
    ),
    "B": (
        "Non mi interessa per niente, non fa per me.",
        "Non mi convince molto, difficilmente lo prenderei.",
        "Mi è indifferente, potrei prenderlo come no.",
        "Mi piace, credo che lo proverei.",
        "Mi piace molto, lo prenderei subito.",
    ),
    "C": (
        "Non lo comprerei mai.",
        "Dubito che lo comprerei.",
        "Forse sì, forse no: dipende.",
        "Penso proprio che lo comprerei.",
        "Lo comprerei appena possibile.",
    ),
}
