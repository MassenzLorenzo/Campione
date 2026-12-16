import json
from pathlib import Path
from typing import Any

import pytest

from motore.scheda import SchedaProdotto, leggi_scheda, scheda_da_dati

CARTELLA_VALIDAZIONE = Path(__file__).resolve().parents[4] / "data" / "validazione" / "prodotti"

SCHEDA: dict[str, Any] = {
    "nome": "Crema viso all'aloe",
    "categoria": "beauty",
    "descrizione": "Crema idratante con aloe vera.",
    "confezione": "Tubetto da 75 ml",
    "prezzo_indicativo": 9.1,
    "canale_vendita": "sito del brand",
}


def test_legge_una_scheda_valida() -> None:
    scheda = scheda_da_dati(SCHEDA)

    assert scheda == SchedaProdotto(
        nome="Crema viso all'aloe",
        categoria="beauty",
        descrizione="Crema idratante con aloe vera.",
        confezione="Tubetto da 75 ml",
        prezzo_indicativo=9.1,
        canale_vendita="sito del brand",
    )


def test_ignora_i_campi_in_piu() -> None:
    scheda = scheda_da_dati({**SCHEDA, "id": "p1", "immagine_url": "x", "fonte_scheda": {}})

    assert scheda.nome == SCHEDA["nome"]


@pytest.mark.parametrize("campo", ["nome", "descrizione", "confezione", "canale_vendita"])
def test_errore_se_manca_un_testo(campo: str) -> None:
    with pytest.raises(ValueError, match=f'campo "{campo}"'):
        scheda_da_dati({**SCHEDA, campo: "  "})


def test_errore_se_la_categoria_non_e_ammessa() -> None:
    with pytest.raises(ValueError, match="food, beauty, altro"):
        scheda_da_dati({**SCHEDA, "categoria": "elettronica"})


@pytest.mark.parametrize("prezzo", [0, -3, "9,10", True, None])
def test_errore_se_il_prezzo_non_e_valido(prezzo: object) -> None:
    with pytest.raises(ValueError, match="prezzo_indicativo"):
        scheda_da_dati({**SCHEDA, "prezzo_indicativo": prezzo})


def test_errore_se_non_e_un_oggetto() -> None:
    with pytest.raises(ValueError, match="oggetto JSON"):
        scheda_da_dati([SCHEDA])


def test_legge_da_file(tmp_path: Path) -> None:
    percorso = tmp_path / "prodotto.json"
    percorso.write_text(json.dumps(SCHEDA), encoding="utf-8")

    assert leggi_scheda(percorso).nome == SCHEDA["nome"]


def test_errore_se_il_file_non_esiste(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="non esiste"):
        leggi_scheda(tmp_path / "manca.json")


def test_errore_se_il_json_non_e_valido(tmp_path: Path) -> None:
    percorso = tmp_path / "rotto.json"
    percorso.write_text('{"nome": ', encoding="utf-8")

    with pytest.raises(ValueError, match="non è un JSON valido"):
        leggi_scheda(percorso)


def test_legge_tutte_le_schede_di_val_01() -> None:
    file = sorted(CARTELLA_VALIDAZIONE.glob("*.json"))

    assert file, f"nessuna scheda in {CARTELLA_VALIDAZIONE}"
    for percorso in file:
        assert leggi_scheda(percorso).prezzo_indicativo > 0
