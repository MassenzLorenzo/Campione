/**
 * Nomi brevi per i tipi del contratto API (CTR-01).
 * I tipi veri sono generati in schema.d.ts da openapi.json: non scriverli a mano.
 */

import type { components } from "./schema";

type Schemi = components["schemas"];

export type Intervallo = Schemi["Intervallo"];
export type Affidabilita = Schemi["Affidabilita"];
export type ValoreConIntervallo = Schemi["ValoreConIntervallo"];
export type Percentuale = Schemi["Percentuale"];
export type RunSimulazione = Schemi["RunSimulazione"];

export type ProdottoInput = Schemi["ProdottoInput"];
export type Prodotto = Schemi["Prodotto"];
export type Test = Schemi["Test"];
export type PrezzoSceltoInput = Schemi["PrezzoSceltoInput"];
export type StepInput = Schemi["StepInput"];

export type TargetInput = Schemi["TargetInput"];
export type Target = Schemi["Target"];
export type Conteggio = Schemi["Conteggio"];

export type RisultatoPricing = Schemi["RisultatoPricing"];
export type RisultatoCompreresti = Schemi["RisultatoCompreresti"];

export type CostiInput = Schemi["CostiInput"];
export type RisultatoMargini = Schemi["RisultatoMargini"];

export type Review = Schemi["Review"];
export type ScenarioInput = Schemi["ScenarioInput"];
export type Scenario = Schemi["Scenario"];
