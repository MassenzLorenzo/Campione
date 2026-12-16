"""Scheda del prodotto che i clienti simulati leggono (MOT-02).

Stessi campi della scheda dello step 1 (schemas/prodotto.py) e delle schede di VAL-01
in data/validazione/prodotti/. I campi in più (id, fonte_scheda, immagine_url) si ignorano:
il motore riceve solo il testo, come le persone del questionario.
"""

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, get_args

Categoria = Literal["food", "beauty", "altro"]
CATEGORIE: tuple[Categoria, ...] = get_args(Categoria)

CAMPI_TESTO = ("nome", "descrizione", "confezione", "canale_vendita")


@dataclass(frozen=True)
class SchedaProdotto:
    nome: str
    categoria: Categoria
    descrizione: str
    confezione: str
    prezzo_indicativo: float
    canale_vendita: str


def _testo(dati: dict[str, object], campo: str) -> str:
    valore = dati.get(campo)
    if not isinstance(valore, str) or not valore.strip():
        raise ValueError(f'Nella scheda manca il campo "{campo}" oppure è vuoto.')
    return valore.strip()


def _categoria(dati: dict[str, object]) -> Categoria:
    valore = dati.get("categoria")
    for c in CATEGORIE:
        if c == valore:
            return c
    ammesse = ", ".join(CATEGORIE)
    raise ValueError(f'La categoria deve essere una tra: {ammesse}. Trovato: "{valore}".')


def _prezzo(dati: dict[str, object]) -> float:
    valore = dati.get("prezzo_indicativo")
    if isinstance(valore, bool) or not isinstance(valore, int | float) or valore <= 0:
        raise ValueError('Il campo "prezzo_indicativo" deve essere un numero maggiore di zero.')
    return float(valore)


def scheda_da_dati(dati: object) -> SchedaProdotto:
    if not isinstance(dati, dict):
        raise ValueError("La scheda prodotto deve essere un oggetto JSON con i campi del prodotto.")
    testi = {campo: _testo(dati, campo) for campo in CAMPI_TESTO}
    return SchedaProdotto(
        nome=testi["nome"],
        categoria=_categoria(dati),
        descrizione=testi["descrizione"],
        confezione=testi["confezione"],
        prezzo_indicativo=_prezzo(dati),
        canale_vendita=testi["canale_vendita"],
    )


def leggi_scheda(percorso: Path) -> SchedaProdotto:
    """Legge una scheda prodotto da un file JSON, con messaggi d'errore in italiano."""
    try:
        testo = percorso.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise ValueError(f"Il file {percorso} non esiste.") from None
    try:
        dati: object = json.loads(testo)
    except json.JSONDecodeError as errore:
        raise ValueError(
            f"Il file {percorso} non è un JSON valido (riga {errore.lineno})."
        ) from None
    return scheda_da_dati(dati)
