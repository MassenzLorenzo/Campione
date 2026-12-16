"""Prova l'elaborazione delle risposte Istat su piccoli CSV di esempio, senza rete."""

from datetime import date

from data.istat.scarica import (
    crea_fonte,
    estrai_famiglie,
    estrai_popolazione,
    estrai_reddito,
    leggi_righe,
)

POPOLAZIONE = """\
DATAFLOW,FREQ,REF_AREA,DATA_TYPE,SEX,AGE,MARITAL_STATUS,TIME_PERIOD,OBS_VALUE
X,A,ITC,JAN,1,Y18,99,2025,100
X,A,ITC,JAN,2,Y18,99,2025,90
X,A,ITC,JAN,1,Y17,99,2025,80
X,A,ITC,JAN,1,Y80,99,2025,70
X,A,ITC,JAN,1,TOTAL,99,2025,1000
X,A,ITC,JAN,1,Y_GE100,99,2025,5
X,A,ITC1,JAN,1,Y18,99,2025,40
X,A,ITC,JAN,1,Y18,99,2024,99
"""

FAMIGLIE = """\
DATAFLOW,FREQ,REF_AREA,INDICATOR,GENDER,AGE_CLASS,PRIVATE_HOUS_STATUS,NUM_MEMB,HOUSEHOLD_TYPE,TIME_PERIOD,OBS_VALUE
X,A,ITG,POPHH_AV,F,Y25-34,P_IN_P1,TOT,HH,2021,10
X,A,ITG,POPHH_AV,F,Y25-34,P_IN_FAM,TOT,HH,2021,99
X,A,ITG,POPHH_AV,T,Y25-34,P_IN_P1,TOT,HH,2021,20
X,A,ITG,POPHH_AV,M,Y_GE85,P_IN_P1,TOT,HH,2021,30
"""

REDDITO = """\
DATAFLOW,FREQ,REF_AREA,DATA_TYPE,MEASURE,FIFTH_EQUIV_HOUSE_INC,TIME_PERIOD,OBS_VALUE
X,A,ITF,REDD_QUINTO,10,1,2024,33.9
X,A,ITF,REDD_QUINTO,10,1,2023,30
X,A,IT,REDD_QUINTO,10,1,2024,20
X,A,ITF,REDD_QUINTO,10,99,2024,100
"""


def test_popolazione_tiene_solo_eta_18_79_e_ultimo_anno() -> None:
    anno, tabella = estrai_popolazione(leggi_righe(POPOLAZIONE))

    assert anno == "2025"
    assert tabella == [["nord-ovest", "F", "18", "90"], ["nord-ovest", "M", "18", "100"]]


def test_famiglie_tiene_sessi_classi_e_posizioni_note() -> None:
    anno, tabella = estrai_famiglie(leggi_righe(FAMIGLIE))

    assert anno == "2021"
    assert tabella == [["isole", "F", "25-34", "solo", "10"]]


def test_reddito_tiene_ripartizioni_quinti_e_ultimo_anno() -> None:
    anno, tabella = estrai_reddito(leggi_righe(REDDITO))

    assert anno == "2024"
    assert tabella == [["sud", "1", "33.9"]]


def test_fonte_cita_istat_licenza_e_data() -> None:
    testo = crea_fonte(
        {"popolazione": "2025", "famiglie": "2021", "reddito": "2024"}, date(2026, 12, 16)
    )

    assert "Istat" in testo
    assert "CC BY 4.0" in testo
    assert "2026-12-16" in testo
