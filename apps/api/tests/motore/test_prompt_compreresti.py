import pytest

from motore.profili import Profilo, descrivi
from motore.prompt_compreresti import VERSIONE_PROMPT, crea_prompt, formatta_prezzo
from motore.scheda import SchedaProdotto

SCHEDA = SchedaProdotto(
    nome="Crema viso all'aloe",
    categoria="beauty",
    descrizione="Crema idratante con aloe vera.",
    confezione="Tubetto da 75 ml",
    prezzo_indicativo=9.1,
    canale_vendita="sito del brand",
)
PROFILO = Profilo(
    id=1,
    eta=34,
    fascia_eta="25-34",
    sesso="F",
    ripartizione="sud",
    quinto_reddito=2,
    posizione="coppia_con_figli",
)


def test_formatta_il_prezzo_come_nel_questionario() -> None:
    assert formatta_prezzo(9.1) == "9,10 €"
    assert formatta_prezzo(14) == "14,00 €"


def test_il_sistema_descrive_il_cliente_e_non_chiede_un_voto() -> None:
    prompt = crea_prompt(SCHEDA, PROFILO)

    assert prompt.sistema.startswith(descrivi(PROFILO))
    assert "senza dare un voto" in prompt.sistema


def test_l_utente_vede_la_scheda_e_la_domanda_del_questionario() -> None:
    prompt = crea_prompt(SCHEDA, PROFILO)

    for testo in (
        SCHEDA.nome,
        SCHEDA.descrizione,
        "Confezione: Tubetto da 75 ml",
        "Prezzo: 9,10 €",
        "Dove si compra: sito del brand",
        "Cosa ne pensi di «Crema viso all'aloe»? Lo compreresti? Perché sì o perché no?",
    ):
        assert testo in prompt.utente


def test_si_puo_mostrare_un_altro_prezzo() -> None:
    assert "Prezzo: 12,50 €" in crea_prompt(SCHEDA, PROFILO, prezzo=12.5).utente


def test_errore_se_il_prezzo_non_e_valido() -> None:
    with pytest.raises(ValueError, match="maggiore di zero"):
        crea_prompt(SCHEDA, PROFILO, prezzo=0)


def test_la_versione_del_prompt_e_indicata() -> None:
    assert VERSIONE_PROMPT == "compreresti-v1"


def test_il_testo_concorda_col_sesso_del_profilo() -> None:
    uomo = Profilo(
        id=2,
        eta=50,
        fascia_eta="45-54",
        sesso="M",
        ripartizione="centro",
        quinto_reddito=4,
        posizione="solo",
    )

    assert "Sii sincera" in crea_prompt(SCHEDA, PROFILO).sistema
    assert "Sii sincero" in crea_prompt(SCHEDA, uomo).sistema
