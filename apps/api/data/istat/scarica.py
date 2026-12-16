"""Scarica da Istat le distribuzioni usate per generare i profili (DAT-01).

Uso, dalla cartella apps/api:

    uv run python -m data.istat.scarica

Fa 3 richieste al servizio SDMX di Istat (limite: 5 richieste al minuto per IP,
oltre scatta un blocco di 1-2 giorni) e salva in questa cartella 3 CSV piccoli
e il file FONTE.md con la fonte e la data di download.
Licenza dei dati: Istat, CC BY 4.0.
"""

import csv
import io
import time
import urllib.request
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

URL_BASE = "https://esploradati.istat.it/SDMXWS/rest/data/IT1"
FORMATO_CSV = "application/vnd.sdmx.data+csv;version=1.0.0"
PAUSA_TRA_RICHIESTE_S = 20
CARTELLA = Path(__file__).parent

ETA_MIN = 18
ETA_MAX = 79

RIPARTIZIONI: dict[str, str] = {
    "ITC": "nord-ovest",
    "ITD": "nord-est",
    "ITE": "centro",
    "ITF": "sud",
    "ITG": "isole",
}
SESSI: dict[str, str] = {"1": "M", "2": "F"}  # dataset popolazione: 1 maschi, 2 femmine
SESSI_CENSIMENTO: dict[str, str] = {"F": "F", "M": "M"}

# Classi d'età del censimento -> fasce dei profili. "Y_UN24" è "fino a 24 anni":
# per la fascia 18-24 è un'approssimazione (vedi FONTE.md).
CLASSI_CENSIMENTO: dict[str, str] = {
    "Y_UN24": "18-24",
    "Y25-34": "25-34",
    "Y35-44": "35-44",
    "Y45-54": "45-54",
    "Y55-64": "55-64",
    "Y65-74": "65-74",
    "Y75-84": "75-79",
}

# Posizioni in famiglia del censimento, a due a due disgiunte: insieme fanno
# tutta la popolazione residente in famiglia.
POSIZIONI: dict[str, str] = {
    "P_IN_P1": "solo",
    "P_IN_FAM_NOCH": "coppia_senza_figli",
    "P_IN_FAM_CHI": "coppia_con_figli",
    "P_IN_FAM_LP": "genitore_solo",
    "P_IN_FAM_SONDAU": "figlio",
    "P_IN_FAM_OTH_RP": "altri_familiari",
    "P_IN_MULTI": "con_altre_persone",
}

_AREE = "+".join(RIPARTIZIONI)


@dataclass(frozen=True)
class Dataset:
    codice: str
    nome: str
    chiave: str

    @property
    def url(self) -> str:
        return f"{URL_BASE},{self.codice},1.0/{self.chiave}?lastNObservations=1"


POPOLAZIONE = Dataset(
    "22_289_DF_DCIS_POPRES1_1",
    "Popolazione residente al 1° gennaio: Italia, regioni, province",
    f"A.{_AREE}.JAN.1+2..99",
)
FAMIGLIE = Dataset(
    "DF_DCSS_POPHH_PHH_1_GC",
    "Popolazione residente in famiglia per sesso, classe di età e posizione nella famiglia "
    "(censimento permanente)",
    f"A.{_AREE}.POPHH_AV.M+F.{'+'.join(CLASSI_CENSIMENTO)}.{'+'.join(POSIZIONI)}..",
)
REDDITO = Dataset(
    "32_38_DF_DCCV_QUINTOREDD_6",
    "Famiglie per quinto di reddito equivalente, per 100 famiglie con le stesse "
    "caratteristiche: regioni",
    "all",
)

Riga = dict[str, str]


def scarica(dataset: Dataset) -> str:
    richiesta = urllib.request.Request(
        dataset.url,
        headers={"Accept": FORMATO_CSV, "User-Agent": "campione-prototipo"},
    )
    with urllib.request.urlopen(richiesta, timeout=180) as risposta:
        testo: str = risposta.read().decode("utf-8-sig")
    return testo


def leggi_righe(testo: str) -> list[Riga]:
    return list(csv.DictReader(io.StringIO(testo)))


def _ultimo_anno(righe: Iterable[Riga]) -> str:
    anni = {r["TIME_PERIOD"] for r in righe}
    if not anni:
        raise ValueError("Nessun dato trovato nella risposta di Istat.")
    return max(anni)


def estrai_popolazione(righe: list[Riga]) -> tuple[str, list[list[str]]]:
    """Righe (ripartizione, sesso, età, persone) per le età da ETA_MIN a ETA_MAX."""
    utili = [
        r
        for r in righe
        if r["REF_AREA"] in RIPARTIZIONI
        and r["DATA_TYPE"] == "JAN"
        and r["SEX"] in SESSI
        and r["MARITAL_STATUS"] == "99"
        and r["AGE"].startswith("Y")
        and r["AGE"][1:].isdigit()
        and ETA_MIN <= int(r["AGE"][1:]) <= ETA_MAX
    ]
    anno = _ultimo_anno(utili)
    tabella = [
        [RIPARTIZIONI[r["REF_AREA"]], SESSI[r["SEX"]], r["AGE"][1:], r["OBS_VALUE"]]
        for r in utili
        if r["TIME_PERIOD"] == anno
    ]
    return anno, sorted(tabella, key=lambda t: (t[0], t[1], int(t[2])))


def estrai_famiglie(righe: list[Riga]) -> tuple[str, list[list[str]]]:
    """Righe (ripartizione, sesso, fascia d'età, posizione in famiglia, persone)."""
    utili = [
        r
        for r in righe
        if r["REF_AREA"] in RIPARTIZIONI
        and r["GENDER"] in SESSI_CENSIMENTO
        and r["AGE_CLASS"] in CLASSI_CENSIMENTO
        and r["PRIVATE_HOUS_STATUS"] in POSIZIONI
    ]
    anno = _ultimo_anno(utili)
    tabella = [
        [
            RIPARTIZIONI[r["REF_AREA"]],
            SESSI_CENSIMENTO[r["GENDER"]],
            CLASSI_CENSIMENTO[r["AGE_CLASS"]],
            POSIZIONI[r["PRIVATE_HOUS_STATUS"]],
            r["OBS_VALUE"],
        ]
        for r in utili
        if r["TIME_PERIOD"] == anno
    ]
    return anno, sorted(tabella)


def estrai_reddito(righe: list[Riga]) -> tuple[str, list[list[str]]]:
    """Righe (ripartizione, quinto, quota di famiglie su 100)."""
    utili = [
        r
        for r in righe
        if r["REF_AREA"] in RIPARTIZIONI
        and r["DATA_TYPE"] == "REDD_QUINTO"
        and r["FIFTH_EQUIV_HOUSE_INC"] in {"1", "2", "3", "4", "5"}
        and r["OBS_VALUE"] != ""
    ]
    anno = _ultimo_anno(utili)
    tabella = [
        [RIPARTIZIONI[r["REF_AREA"]], r["FIFTH_EQUIV_HOUSE_INC"], r["OBS_VALUE"]]
        for r in utili
        if r["TIME_PERIOD"] == anno
    ]
    return anno, sorted(tabella)


def salva_csv(percorso: Path, intestazione: list[str], tabella: list[list[str]]) -> None:
    with percorso.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(intestazione)
        writer.writerows(tabella)


def crea_fonte(anni: dict[str, str], scaricato_il: date) -> str:
    righe = [
        "# Dati Istat per i profili (DAT-01)",
        "",
        "Fonte: **Istat**, banca dati IstatData, servizio SDMX `https://esploradati.istat.it/SDMXWS`.",
        "Licenza: **Creative Commons Attribuzione 4.0 (CC BY 4.0)**. "
        'Citare: "Fonte: elaborazione Campione su dati Istat".',
        f"Scaricati il: **{scaricato_il.isoformat()}** con `uv run python -m data.istat.scarica`.",
        "",
        "| File | Dataset Istat | Anno dei dati |",
        "|---|---|---|",
        f"| `popolazione.csv` | `{POPOLAZIONE.codice}`: {POPOLAZIONE.nome} "
        f"| {anni['popolazione']} |",
        f"| `famiglie.csv` | `{FAMIGLIE.codice}`: {FAMIGLIE.nome} | {anni['famiglie']} |",
        f"| `reddito.csv` | `{REDDITO.codice}`: {REDDITO.nome} | {anni['reddito']} |",
        "",
        "## Cosa contengono",
        f"- `popolazione.csv`: persone residenti al 1° gennaio per ripartizione, sesso ed età "
        f"singola, solo dai {ETA_MIN} ai {ETA_MAX} anni.",
        "- `famiglie.csv`: persone che vivono in famiglia per ripartizione, sesso, fascia d'età "
        "e posizione nella famiglia (7 posizioni disgiunte).",
        "- `reddito.csv`: quante famiglie su 100 stanno in ciascun quinto di reddito "
        "equivalente nazionale, per ripartizione.",
        "",
        "## Approssimazioni",
        "- Istat non pubblica una tabella che incroci tutte le variabili. Età, sesso e "
        "ripartizione sono incrociati davvero; la posizione in famiglia dipende da "
        "ripartizione, sesso e fascia d'età; il reddito dipende solo dalla ripartizione.",
        '- La fascia 18-24 usa la classe del censimento "fino a 24 anni", che comprende '
        "anche i minorenni: la quota di chi vive con i genitori è sovrastimata.",
        "- La fascia 75-79 usa la classe del censimento 75-84.",
        "- I quinti di reddito contano le famiglie, non le persone.",
        "- Censimento e popolazione hanno anni diversi (vedi tabella).",
        "",
    ]
    return "\n".join(righe)


def main() -> None:
    anni: dict[str, str] = {}

    anni["popolazione"], popolazione = estrai_popolazione(leggi_righe(scarica(POPOLAZIONE)))
    salva_csv(
        CARTELLA / "popolazione.csv", ["ripartizione", "sesso", "eta", "persone"], popolazione
    )
    time.sleep(PAUSA_TRA_RICHIESTE_S)

    anni["famiglie"], famiglie = estrai_famiglie(leggi_righe(scarica(FAMIGLIE)))
    salva_csv(
        CARTELLA / "famiglie.csv",
        ["ripartizione", "sesso", "fascia_eta", "posizione", "persone"],
        famiglie,
    )
    time.sleep(PAUSA_TRA_RICHIESTE_S)

    anni["reddito"], reddito = estrai_reddito(leggi_righe(scarica(REDDITO)))
    salva_csv(CARTELLA / "reddito.csv", ["ripartizione", "quinto", "quota"], reddito)

    (CARTELLA / "FONTE.md").write_text(
        crea_fonte(anni, date.today()), encoding="utf-8", newline="\n"
    )
    print(f"Salvati i dati Istat in {CARTELLA}: {anni}")


if __name__ == "__main__":
    main()
