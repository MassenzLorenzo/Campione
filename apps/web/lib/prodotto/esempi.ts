/**
 * Esempi di compilazione della scheda prodotto, uno food e uno beauty (S1-02).
 * Sono prodotti INVENTATI, scritti solo per mostrare come compilare la scheda:
 * nomi, descrizioni e prezzi non vengono da dati reali.
 */

import type { ValoriScheda } from "./scheda";

export interface EsempioScheda {
  titolo: string;
  valori: ValoriScheda;
}

export const ESEMPI: readonly EsempioScheda[] = [
  {
    titolo: "Esempio food",
    valori: {
      nome: "Crema spalmabile al pistacchio",
      categoria: "food",
      descrizione:
        "Crema dolce spalmabile con il 40% di pistacchi, senza olio di palma e senza glutine. Da usare sul pane, nei dolci o a cucchiaiate.",
      confezione: "Vasetto di vetro da 200 g con tappo in metallo",
      prezzo: "7,90",
      canale_vendita: "Negozio online del marchio e botteghe di specialità",
    },
  },
  {
    titolo: "Esempio beauty",
    valori: {
      nome: "Crema mani al fico",
      categoria: "beauty",
      descrizione:
        "Crema mani nutriente con estratto di fico e burro di karité. Si assorbe in fretta e non unge.",
      confezione: "Tubetto in alluminio da 75 ml, in astuccio di carta riciclata",
      prezzo: "14",
      canale_vendita: "Profumerie e negozio online",
    },
  },
];
