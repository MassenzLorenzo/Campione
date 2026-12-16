# Dati Istat per i profili (DAT-01)

Fonte: **Istat**, banca dati IstatData, servizio SDMX `https://esploradati.istat.it/SDMXWS`.
Licenza: **Creative Commons Attribuzione 4.0 (CC BY 4.0)**. Citare: "Fonte: elaborazione Campione su dati Istat".
Scaricati il: **2026-12-16** con `uv run python -m data.istat.scarica`.

| File | Dataset Istat | Anno dei dati |
|---|---|---|
| `popolazione.csv` | `22_289_DF_DCIS_POPRES1_1`: Popolazione residente al 1° gennaio: Italia, regioni, province | 2025 |
| `famiglie.csv` | `DF_DCSS_POPHH_PHH_1_GC`: Popolazione residente in famiglia per sesso, classe di età e posizione nella famiglia (censimento permanente) | 2021 |
| `reddito.csv` | `32_38_DF_DCCV_QUINTOREDD_6`: Famiglie per quinto di reddito equivalente, per 100 famiglie con le stesse caratteristiche: regioni | 2024 |

## Cosa contengono
- `popolazione.csv`: persone residenti al 1° gennaio per ripartizione, sesso ed età singola, solo dai 18 ai 79 anni.
- `famiglie.csv`: persone che vivono in famiglia per ripartizione, sesso, fascia d'età e posizione nella famiglia (7 posizioni disgiunte).
- `reddito.csv`: quante famiglie su 100 stanno in ciascun quinto di reddito equivalente nazionale, per ripartizione.

## Approssimazioni
- Istat non pubblica una tabella che incroci tutte le variabili. Età, sesso e ripartizione sono incrociati davvero; la posizione in famiglia dipende da ripartizione, sesso e fascia d'età; il reddito dipende solo dalla ripartizione.
- La fascia 18-24 usa la classe del censimento "fino a 24 anni", che comprende anche i minorenni: la quota di chi vive con i genitori è sovrastimata.
- La fascia 75-79 usa la classe del censimento 75-84.
- I quinti di reddito contano le famiglie, non le persone.
- Censimento e popolazione hanno anni diversi (vedi tabella).
