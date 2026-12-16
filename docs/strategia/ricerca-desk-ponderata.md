# Ricerca di mercato ponderata (desk research)

**Task:** STR-01 (#41) · **Data:** 16 dicembre 2026 · **Sostituisce**, su decisione dell'assegnatario del 16/12/2026 (da ratificare con Lorenzo nella review), le 8 conversazioni previste da STR-01. Le conversazioni restano un'attività utile per GTM-01 (#45).

> Cosa è e cosa non è: questa è una ricerca **desk** fatta su fonti pubbliche. Non è evidenza da clienti: non dimostra che un brand abbia il problema né che sia disposto a pagare 390 € o 1.490 €. Per questo la decisione resta una **proposta** da rivedere con i primi contatti commerciali. Le fonti sono divise tra **100% verificabili** (ufficiali/primarie) e **non 100% verificabili** (terze parti, parziali o stime dichiarate); i dati che non esistono sono segnati come **dati mancanti** e **non vengono stimati da noi**. I punteggi sono un indice di priorità con regole dichiarate, non stime di fatturato.

## 1. Risultato ponderato

Pesi decisi prima dei punteggi (somma 100), scala 1–5, punteggio finale su 100 = somma(peso × punteggio) / 5.

| Criterio | Peso | Beauty | Food & beverage | Perché (dato verificato) |
|---|---:|---:|---:|---|
| **Dimensione e crescita del mercato** | 25 | **4** | **5** | Food: industria 204 mld € nel 2025 (stima CREA, +5,4% alimentare, −1,4% bevande; Eurostat +3,5% fatturato aggregato). Beauty: fatturato 18 mld € nel 2025 (+2,5%), consumi 12,8 mld (+3,2%). |
| **Propensione al canale online** | 25 | **5** | **3** | Beauty: 35,3% delle aziende del settore ha e-commerce (massima incidenza tra i settori, 2026); consumi digitali +11,2% nel 2025 contro +2,3% dei canali tradizionali; e-commerce 9,4% dei consumi 2024. Food: acquisti online Food & Grocery 4,9 mld € nel 2025 (+7% consuntivo), ma la spesa domestica resta in supermercati/ipermercati/discount (quote 2025 pubblicate); l'incidenza % delle aziende food con e-commerce **non è pubblicata**. |
| **Frequenza di lancio / prodotti nuovi** | 15 | **4** | **5** | Food: 11.343 nuovi prodotti arrivati a scaffale nel 2024 nel paniere monitorato (7,8% del paniere; 73,6% alimentari; 3,2% del fatturato). Beauty: lanci documentati (295 con claim protezione UV nel 2024 = 7,7% del totale; 2.622 naturali nel 2023 = 63,9%), ma **totale lanci non pubblicato**. |
| **Spazio competitivo per un panel italiano** | 15 | **3** | **3** | In Italia non ho trovato un self-service italiano con panel calibrato e margine d'errore pubblicato; ci sono agenzie/istituti (Ipsos, e fornitori associati Assirm) e piattaforme estere (neuroflash, SYMAR, ecc.). Evidenza di assenza, non censimento. |
| **Dati pubblici riusabili** | 10 | **4** | **4** | Per entrambi: banche dati prodotto aperte con licenza ODbL (Open Beauty Facts per il beauty, Open Food Facts per il food) e dati demografici Istat CC BY 4.0. Copertura dei prodotti italiani non misurata. |
| **Raggiungibilità con budget zero** | 10 | **4** | **3** | Beauty: 5.000 imprese nel perimetro Cosmetica Italia (2024), manifattura C20.42 con 24 addetti medi per impresa (Eurostat 2024). Food: 57.546 imprese attive (2025), 40,6% ditte individuali, 33,1% società di capitale, 9,1 addetti medi nell'alimentare (2024). |
| **Totale ponderato** | **100** | **82/100** | **78/100** | Somma: beauty 4,10/5; food 3,90/5. |

**Calcolo mostrato:** Beauty = (4×25 + 5×25 + 4×15 + 3×15 + 4×10 + 4×10) / 5 = 82. Food = (5×25 + 3×25 + 5×15 + 3×15 + 4×10 + 3×10) / 5 = 78.

### Sensibilità ai pesi

| Scenario | Beauty | Food | Vincitore |
|---|---:|---:|---|
| **Base** (mercato 25, online 25, altri 15/15/10/10) | **82** | 78 | Beauty |
| **Mercato prevalente** (mercato 35, online 15, altri invariati) | 80 | **82** | Food |
| **Online prevalente** (online 35, mercato 15, altri invariati) | **84** | 74 | Beauty |

**Lettura:** con i pesi di base il **beauty è primo di 4 punti**, ma il margine non è robusto: se si dà più peso alla dimensione del mercato, il food supera il beauty; se si dà più peso al canale online, il beauty vince più nettamente. Il risultato conferma la proposta dell'ADR 0006 (beauty primo, food secondo) con **confidenza media-bassa**, non la rende definitiva. Anche il food resta un secondo verticale plausibile.

### Agenzie: non incluse nel punteggio

Non ci sono dati verificati sulla spesa delle agenzie italiane per personas/synthetic data né sul numero di agenzie che offrono questi servizi: **dati mancanti**, nessuna stima nostra. Dati ufficiali di contesto (Eurostat 2024): agenzie pubblicitarie 28.256 imprese e 11.089,30 mln € di fatturato; pubbliche relazioni 9.085 imprese e 1.553,11 mln €; ricerche di mercato 5.290 imprese e 1.345,01 mln €. Assirm riporta +4,4% di fatturato delle imprese associate nel primo semestre 2025. Restano un canale da testare (3 agenzie) dentro GTM-01 (#45), non il primo verticale.

## 2. Regole di punteggio

- **5** = evidenza pubblicata molto forte e favorevole; **4** = favorevole ma con un dato mancante o un limite; **3** = misto o evidenza parziale; **2** = sfavorevole; **1** = molto sfavorevole.
- Per ogni criterio il voto è un **giudizio ancorato ai dati citati**, non un calcolo o una stima di quantità mancanti. Se il dato manca, il voto è tenuto basso e la confidenza è segnata "bassa": il campo "dati mancanti" non diventa zero e non viene inventato.
- **Confidenza:** alta per mercato (fonti ufficiali); media-bassa per gli altri criteri (dati parziali, assenza di censimento, copertura non misurata). La sensibilità ai pesi mostra quanto il risultato dipenda dalle scelte.

## 3. Fonti 100% verificabili (ufficiali o primarie, consultate il 16/12/2026)

| Dato | Valore pubblicato | Fonte e data |
|---|---|---|
| Fatturato industria alimentare e bevande 2025 | **204 mld €** (stima CREA); alimentare 175,9 mld; bevande 27,8 mld; 16,8% del manifatturiero; alimentare +5,4%, bevande −1,4%; 2024 rivisto a 197 mld | [CREA, comunicato 24/11/2026](https://www.crea.gov.it/it/-/industria-alimentare-e-bevande-204-miliardi-di-fatturato-nel-2025-crescono-valore-aggiunto-occupazione-ed-export) e [rapporto integrale](https://www.crea.gov.it/documents/68457/0/Rapporto+IAB+2026_web_DEF_19.11.2026.pdf/52a99019-4805-ee5b-0d11-eaaed2e46432?t=1795614069040) |
| Fatturato e produzione aggregati food & beverage 2025 | Fatturato **+3,5%**, produzione **+1,8%** (valori Eurostat imputati, flag `i`) | [Eurostat STS_INTV_A](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_intv_a?geo=IT&time=2025&nace_r2=C10_C11), [STS_INPR_A](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_a?geo=IT&time=2025&nace_r2=C10_C11), aggiornamento 16/12/2026 |
| Export food & beverage 2025 | **61.568,7 mln €** (+4,6%); alimentare 49.550,4 mln (+6,6%), bevande 12.018,3 mln (−2,7%) | [CREA su dati Istat, 25/08/2026](https://www.crea.gov.it/documents/68457/0/Rapporto+commercio+estero+2025+%283%29.pdf/6ae9981b-9f16-e879-03ad-3144dce8b98b?t=1789128059877) |
| Imprese food & beverage 2025 | **57.546 attive** (−1,3%), 65.928 registrate; 40,6% ditte individuali; 33,1% società di capitale; addetti 479.071 (2024; alimentare 437.469, bevande 41.600; 9,1 e 13 addetti medi); unità di lavoro 464 mila (+0,8%) | [CREA, rapporto 24/11/2026](https://www.crea.gov.it/documents/68457/0/Rapporto+IAB+2026_web_DEF_19.11.2026.pdf/52a99019-4805-ee5b-0d11-eaaed2e46432?t=1795614069040) |
| Imprese food per classe di addetti 2024 (Eurostat) | C10: **47.296** totali (39.654 con 0–9; 4.522 10–19; 2.044 20–49; 911 50–249; 165 250+). C11: **3.047** totali (2.404; 310; 198; 114; 21) | [Eurostat SBS_SC_OVW](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw?geo=IT&time=2024&nace_r2=C10&nace_r2=C11&nace_r2=C2042&nace_r2=M7311&nace_r2=M732&indic_sbs=ENT_NR), aggiornamento 30/09/2026 |
| Fatturato cosmetica 2025 (consuntivo) | **18 mld €** (+2,5%); mercato italiano 9,4 mld (+1,2%); export 8,6 mld (+4,1%); consumi 12,8 mld (+3,2%); canali digitali +11,2%, tradizionali +2,3%, professionali +0,7% | [Cosmetica Italia, Scenario economico 2026, settembre 2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Scenario-economico-2026.pdf) e [presentazione Assolombarda 16/09/2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Convegno-Assolombarda-16-settembre.pdf) |
| E-commerce cosmetico 2024 | **9,4%** dei consumi cosmetici (1.262 mln €), +13,5% sul 2023 | [Cosmetica Italia, Rapporto Annuale 2025, 09/07/2025](https://www.cosmeticaitalia.it/documenti/a_centrostudi/beauty_report/Rapporto-Annuale-25-sintesi.pdf), p. 14; [La multicanalità, 02/04/2025](https://www.cosmeticaitalia.it/centro-studi/La-multicanalita-dei-cosmetici-online-e-offline) |
| Consumi cosmetici per canale 2024 | Mass market e altri incluso monomarca **41,1%**; profumeria 20,7%; farmacia 16,6%; **e-commerce 9,4%**; erboristeria 4,6%; acconciatura 2,7%; estetica 1,6% (nota: il rapporto ha un'incongruenza interna sulle vendite dirette, 2,7% nel testo e 3,3% nel grafico) | [Cosmetica Italia, Rapporto Annuale 2025](https://www.cosmeticaitalia.it/documenti/a_centrostudi/beauty_report/Rapporto-Annuale-25-sintesi.pdf), p. 14 |
| Imprese e occupati cosmetica | **5.000 imprese** (2024), 48.000 occupati diretti, 440.000 nell'intero sistema; manifattura C20.42: **1.029 imprese**, 24.869 occupati, **24** occupati medi, fatturato netto 8.662,84 mln € (2024) | [Cosmetica Italia](https://www.cosmeticaitalia.it/conoscere-lindustria-cosmetica/La-cosmetica-italiana), consultata 16/12/2026; [Eurostat SBS_OVW_ACT](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_ovw_act?geo=IT&time=2024&nace_r2=C2042&indic_sbs=ENT_NR), 30/09/2026 |
| Filiera cosmetica estesa 2025 | 49 mld € (+1,9%), valore aggiunto 31,5 mld, 500.000 occupati; diretti ~105.000 (TEHA); outlook 2025 riporta 63.000 addetti diretti (preconsuntivo) | [TEHA per Cosmetica Italia, luglio 2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Atti_convegni/Rapporto-integrale-Osservatorio-2026-Cosmetica-Italia-TEHA_Luglio-2026.pdf); [Outlook 2025, marzo 2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Outlook-2025-ita.pdf) |
| Concentrazione fatturato beauty 2025 | <2 mln €: 4,3%; 2–10 mln: 11,6%; 10–50 mln: 21,4%; >50 mln: 62,7% | [Cosmetica Italia, Scenario economico 2026](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Scenario-economico-2026.pdf) |
| E-commerce in Italia 2026 | **87.000 aziende attive** (−4,4% da 91.000); 47.000 società di capitale (54%) generano il 96,1% del fatturato; oltre 90% micro/piccole; incidenza sul totale aziende 1,3%, società di capitale 2,6%; micro 68,4%, piccole 23% | [Netcomm e Cribis, 04/05/2026](https://www.consorzionetcomm.it/quasi-22-000-nuove-aziende-italiane-sono-andate-online-nellultimo-anno-oltre-il-90-di-queste-sono-micro-piccole-imprese/) |
| Incidenza e-commerce per settore 2026 | **Cosmetica 35,3%** (prima), giocattoli 33,5%, editoria 24,7%; cosmetica +5,9% di aziende con e-commerce; food & beverage **4.712 società di capitale** con e-commerce; incidenza % food **non pubblicata** | Stessa fonte Netcomm-Cribis, 04/05/2026 |
| Canali spesa alimentare domestica 2025 | Supermercati **40,5%**, ipermercati **22,1%**, liberi servizi 5,1%, discount **22,1%**, dettaglio tradizionale 10,2% (dati come pubblicati; non sommiamo noi i canali) | [ISMEA–NielsenIQ, 13/05/2026](https://www.ismeamercati.it/flex/cm/pages/ServeAttachment.php/L/IT/D/1%252Ff%252F5%252FD.64df93fe1c584e8aaa32/P/BLOB%3AID%3D13855/E/pdf?mode=download); [Rapporto ISMEA 05/11/2026](https://www.ismeamercati.it/flex/cm/pages/ServeAttachment.php/L/IT/D/1%252F8%252Ff%252FD.a1f9a99d16671381da2d/P/BLOB%3AID%3D14036/E/pdf?mode=download) |
| Acquisti online Food & Grocery 2025 | **4,9 mld €** (previsione di maggio 2025); crescita consuntivo **+7%** 2025/2024; food delivery 46% dell'online alimentare nella rilevazione di maggio | [Osservatorio eCommerce B2C Netcomm–Politecnico, 27/05/2025](https://www.osservatori.net/comunicato/ecommerce-b2c/ecommerce-b2c-di-prodotto-in-Italia-nel-2025) e [consuntivo 17/02/2026](https://www.osservatori.net/comunicato/ecommerce-b2c/ecommerce-retail-italia-mercato) |
| Nuovi prodotti food nel paniere monitorato 2024 | **11.343** prodotti nuovi assenti nel 2023 e arrivati a scaffale nel 2024; **7,8%** del paniere; **73,6%** alimentari; **3,2%** del fatturato del paniere | [GS1 Italy, Osservatorio Immagino 17ª edizione, giugno 2025](https://servizi.gs1it.org/osservatori/osservatorio-immagino-17/) |
| Lanci cosmetici documentati | **295** lanci con claim di protezione UV nel 2024 (= **7,7%** del totale dei lanci; +17,1% sul 2023); **2.622** lanci naturali/sostenibili nel 2023 (= **63,9%** del totale); serie storica: 3.720 cosmetici immessi in Italia nel 2017 | [Cosmetica Italia/Mintel, 12/04/2025](https://www.cosmeticaitalia.it/documenti/a_centrostudi/Atti_convegni/Isolda-COSMETIC-SUMMIT-12-aprile.pdf); [Cosmetica Italia, marzo 2018](https://www.cosmeticaitalia.it/documenti/appuntamenti/Cosmoprof/p/Gian_Andrea_Positano_Il_mercato_del_cosmetico_naturale_e_la_sua_evoluzione.pdf) |
| Agenzie e ricerche in Italia 2024 (Eurostat) | Pubblicità (73.11): **28.256 imprese**, 71.577 occupati, 11.089,30 mln € fatturato; PR (70.21): 9.085 imprese, 13.874 occupati, 1.553,11 mln €; ricerche di mercato (73.2): **5.290 imprese**, 11.205 occupati, 1.345,01 mln €; nella ricerca 5.203 imprese con 0–9 occupati, 48 con 10–19, 19 con 20–49, 15 con 50–249, 5 con 250+ | [Eurostat SBS_OVW_ACT](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_ovw_act?geo=IT&time=2024&nace_r2=M7311&nace_r2=M732&indic_sbs=ENT_NR&indic_sbs=NETTUR_MEUR&indic_sbs=EMP_NR), [SBS_SC_OVW](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw?geo=IT&time=2024&nace_r2=C10&nace_r2=C11&nace_r2=C2042&nace_r2=M7311&nace_r2=M732&indic_sbs=ENT_NR), 30/09/2026 |
| Banche dati prodotto aperte | Open Food Facts e Open Beauty Facts: database ODbL, contenuti DbCL, immagini CC BY-SA; Open Beauty Facts dichiara oltre 81.000 prodotti | [Open Food Facts](https://world.openfoodfacts.org/data); [Open Beauty Facts](https://world.openbeautyfacts.org/data) |
| Dati demografici Istat | Licenza CC BY 4.0, uso commerciale consentito con attribuzione | [Istat, note legali](https://www.istat.it/it/note-legali) |

## 4. Fonti non 100% verificabili (terze parti, parziali o con limiti)

| Dato | Valore e limite | Fonte |
|---|---|---|
| Nuovi prodotti alimentari 2024 | **8.348** novità alimentari; numero riportato dal giornale, non dalla tavola primaria (perimetro GS1 Immagino) | [Il Sole 24 Ore, 01/07/2025](https://www.ilsole24ore.com/art/come-cambia-carrello-spesa-2024-8348-novita-prodotti-alimentari-AHA6OdUB) |
| Nuovi prodotti a scaffale 2025 | **6.422** novità in un sottoinsieme nutrizionale più stretto; non confrontabile con il 2024 | [GIFT su Osservatorio Immagino XIX, 20/09/2026](https://www.greatitalianfoodtrade.it/notizie/osservatorio-immagino-xix-edizione); [GS1 Italy, 19ª edizione](https://servizi.gs1it.org/osservatori/osservatorio-immagino-19/) |
| Mercato italiano delle ricerche di mercato | **635 mln €** riportati dalla stampa specializzata; pubblicazione primaria Assirm non trovata | [ItaliaOggi, 19/11/2025](https://www.italiaoggi.it/marketing-e-media/marketing/indagini-di-mercato-il-mercato-cresce-del-4-4-nel-1-semestre-del-2025-qfibjirv) |
| Crescita imprese associate Assirm | +2,3% nel 2024 e +4,4% nel primo semestre 2025; perimetro delle associate, non dell'intero mercato | [Assirm, area stampa](https://www.assirm.it/area_stampa), [comunicato 23/09/2025](https://www.assirm.it/area_stampa/il-settore-delle-ricerche-di-mercato-cresce-del-4-4-fiducia-e-investimenti-in-forte-aumento) |
| Agenzie digitali italiane | 28.474 imprese, 156.226 addetti, 21,6 mld €; oltre 90% con meno di 10 addetti; dato 2020 e perimetro funzionale diverso | [UNA–Prometeia, settembre 2020](https://unacom.it/wp-content/uploads/2020/09/REPORT-Ricerca-Agenzie-Digitali-2020.pdf) |
| Negozi Shopify in Italia | Nessun dato ufficiale Shopify; stime di terze parti il 15/12/2026 da 34.965 a 87.282, con Store Leads a 64.042 (04/12/2026); il valore ~61.000 del documento di contesto non è confermato da una fonte primaria | [Store Leads](https://storeleads.app/reports/shopify/IT/top-stores), [StoreRadar](https://www.storeradar.io/shopify-stores/country/italy), [ShopRank](https://shoprank.com/countries/italy/shopify-stores), [EachSpy](https://www.eachspy.com/shopify/stores-in-italy), [MyLeadFox](https://myleadfox.com/directory/italy/shopify) |
| Partecipanti Prolific italiani | 5.322 attivi negli ultimi 90 giorni (1,9% del totale) secondo un tracker indipendente; dato non ufficiale, da verificare in Prolific | [Prolific Tea](https://prolifictea.com/stats), 14/12/2026 |
| Offerta italiana di personas/synthetic AI | Esistono fornitori che dichiarano servizi (G&G Associated, Predicta, PEOPLE in Assirm; Ipsos PersonaBot/synthetic data), ma **numero di agenzie e spesa non sono verificati** | [Assirm — G&G](https://www.assirm.it/en/aziende_associate/gg-associated-2), [Predicta](https://www.assirm.it/en/aziende_associate/predicta-2), [PEOPLE](https://www.assirm.it/en/aziende_associate/people-2), [Ipsos PersonaBot](http://www.ipsos.com/it-it/ipsos-personabot-soluzione-ai-migliorare-ricerca-segmentazione) |
| Sondaggio AI Assirm 2024 | 114 rispondenti (91 completi, 23 parziali) al Forum; non è un campione rappresentativo delle agenzie italiane | [Assirm, 28/02/2025](https://www.assirm.it/wp-content/uploads/2025/02/Report_Survey_Forum_Assirm.pdf) |
| Prezzi e dichiarazioni dei concorrenti | Listini ufficiali letti sui siti il 16/12/2026 (es. SYMAR 99 €/mese, neuroflash 42 €/mese, Prediko 49 $/mese); le dichiarazioni di accuratezza e la copertura italiana sono dichiarazioni del fornitore, non verificate in modo indipendente | Vedi sezione 3 di `review-direzione.md` |

## 5. Dati mancanti (nessuna nostra stima)

| Dato mancante | Cosa non abbiamo fatto |
|---|---|
| Percentuale di aziende food & beverage con e-commerce sul totale del settore (2026) | Non l'abbiamo ricavata da 4.712 / totale imprese: sono perimetri diversi |
| Numero di società di capitali cosmetiche con e-commerce | Non stimato |
| Quota e-commerce sui consumi cosmetici 2025 e ripartizione definitiva per canale 2025 | Non stimata: abbiamo solo il dato 2024 e i valori assoluti preconsuntivo 2025 |
| Numero complessivo di imprese cosmetiche 2025 e quota di micro/piccole | Non stimati |
| Spesa delle imprese food e beauty in ricerche di mercato; quota digitale della spesa | Non stimata: pubblicazioni primarie Assirm/ESOMAR non accessibili |
| Numero totale di nuovi prodotti alimentari 2025 su tutti i canali e di nuovi cosmetici 2024/2025 | Non stimato; non ricavato da quote percentuali |
| Frequenza media di lancio per singola azienda food o beauty | Non stimata |
| Quota online della spesa alimentare domestica e quota aggregata GDO | Non stimate; non abbiamo sommato percentuali pubblicate |
| Numero di agenzie italiane che offrono personas, synthetic data o ricerche con AI | Non stimato |
| Valore del mercato delle ricerche di mercato da fonte primaria e spesa per settore committente | Non stimati |

**Conseguenza:** i criteri con più dati mancanti (frequenza di lancio, spazio competitivo, raggiungibilità) abbassano la confidenza del risultato. I dati mancanti **non** valgono zero e non sono stati sostituiti da stime nostre.

## 6. Cosa dice e cosa non dice questa ricerca

**Dice:** con dati pubblici verificati e criteri dichiarati, il **beauty è il primo verticale di poco** (82 contro 78 su 100), grazie alla maggiore propensione al canale online e ai dati di mercato/lancio solidi; il food vince sulla dimensione del mercato e, se si pesa di più quel criterio, supera il beauty. Le agenzie hanno un tessuto ampio (oltre 28.000 agenzie pubblicitarie e 5.290 imprese di ricerche nel 2024) ma dati mancanti sul bisogno specifico.

**Non dice:** se i brand pagherebbero 390 € o 1.490 €, quanto sia urgente il problema, quanto spendano oggi in test. Queste erano le domande delle 8 conversazioni, che non sono state fatte. Quindi la decisione dell'ADR 0006 resta una **proposta basata sulla ricerca desk**, da verificare con i primi contatti di GTM-01 (#45), e non va presentata nei materiali commerciali come validata da clienti.
