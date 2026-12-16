"use client";

import { Suspense, use } from "react";
import { browser } from "react-dom";
import {
  Area,
  CartesianGrid,
  ComposedChart,
  Legend,
  Line,
  ReferenceArea,
  ReferenceLine,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { cn } from "@/lib/utils";
import { formatta, type FormatoNumero } from "@/lib/formato";
import {
  chiaveBanda,
  descriviValore,
  serieConBanda,
  unisciSerie,
  type ColoreSerie,
  type SerieGrafico,
} from "@/lib/grafico";

const COLORI: Record<ColoreSerie, string> = {
  blu: "var(--color-blu)",
  arancio: "var(--color-arancio)",
  verde: "var(--color-verde)",
  grigio: "var(--color-ardesia)",
};

const TESTO_ASSI = { fontSize: 12, fill: "var(--color-inchiostro-tenue)" };

export interface FasciaEvidenziata {
  da: number;
  a: number;
  etichetta: string;
}

export interface LineaRiferimento {
  y: number;
  etichetta: string;
}

export interface GraficoConBandaProps {
  /** Titolo del grafico, letto anche dagli screen reader. */
  titolo: string;
  serie: readonly SerieGrafico[];
  etichettaX: string;
  etichettaY: string;
  formatoX: FormatoNumero;
  formatoY: FormatoNumero;
  /** Una fascia di x da evidenziare, per esempio i prezzi consigliati. */
  fascia?: FasciaEvidenziata;
  /** Una linea orizzontale di riferimento, per esempio il pareggio. */
  lineaY?: LineaRiferimento;
  altezza?: number;
  nota?: string;
  className?: string;
}

type PropsDisegno = Omit<GraficoConBandaProps, "titolo" | "etichettaY" | "nota" | "className"> & {
  altezza: number;
};

/**
 * Il disegno vero e proprio. Recharts misura il contenitore e genera id
 * casuali: si disegna solo nel browser, mai durante il prerendering.
 */
function Disegno({
  serie,
  etichettaX,
  formatoX,
  formatoY,
  fascia,
  lineaY,
  altezza,
}: PropsDisegno) {
  use(browser("Recharts misura il contenitore e usa valori casuali"));

  const righe = unisciSerie(serie);
  const conBanda = serie.filter(serieConBanda);

  return (
    <ComposedChart
      responsive
      data={righe}
      style={{ width: "100%", height: altezza }}
      margin={{ top: 8, right: 12, bottom: 20, left: 0 }}
    >
      <CartesianGrid stroke="var(--border)" strokeDasharray="3 3" vertical={false} />
      <XAxis
        dataKey="x"
        type="number"
        domain={["dataMin", "dataMax"]}
        tick={TESTO_ASSI}
        tickFormatter={(x: number) => formatta(x, formatoX)}
        label={{ value: etichettaX, position: "insideBottom", offset: -14, ...TESTO_ASSI }}
      />
      <YAxis
        width={72}
        tick={TESTO_ASSI}
        tickFormatter={(y: number) => formatta(y, formatoY)}
      />
      {fascia && (
        <ReferenceArea
          x1={fascia.da}
          x2={fascia.a}
          fill="var(--color-blu)"
          fillOpacity={0.08}
          label={{ value: fascia.etichetta, position: "insideTop", ...TESTO_ASSI }}
        />
      )}
      {lineaY && (
        <ReferenceLine
          y={lineaY.y}
          stroke="var(--color-inchiostro)"
          label={{ value: lineaY.etichetta, position: "insideTopLeft", ...TESTO_ASSI }}
        />
      )}
      {conBanda.map((s) => (
        <Area
          key={chiaveBanda(s.id)}
          dataKey={chiaveBanda(s.id)}
          name={`${s.etichetta}, margine d'errore`}
          type="monotone"
          stroke="none"
          fill={COLORI[s.colore]}
          fillOpacity={0.18}
          legendType="none"
          activeDot={false}
          connectNulls
          isAnimationActive={false}
        />
      ))}
      {serie.map((s) => (
        <Line
          key={s.id}
          dataKey={s.id}
          name={s.etichetta}
          type="monotone"
          stroke={COLORI[s.colore]}
          strokeWidth={s.tratteggiata ? 1.5 : 2.5}
          strokeDasharray={s.tratteggiata ? "6 4" : undefined}
          dot={false}
          connectNulls
          isAnimationActive={false}
        />
      ))}
      <Tooltip
        formatter={(valore) => descriviValore(valore, formatoY)}
        labelFormatter={(x) => `${etichettaX}: ${descriviValore(x, formatoX)}`}
      />
      {serie.length > 1 && (
        <Legend
          verticalAlign="top"
          align="right"
          wrapperStyle={{ fontSize: 12, paddingBottom: 8 }}
        />
      )}
    </ComposedChart>
  );
}

/** Una o più linee, ognuna con la sua banda d'errore (Recharts). */
export function GraficoConBanda({
  titolo,
  etichettaY,
  nota,
  className,
  altezza = 280,
  ...disegno
}: GraficoConBandaProps) {
  const haBanda = disegno.serie.some(serieConBanda);

  return (
    <figure className={cn("flex flex-col gap-2", className)}>
      <figcaption className="font-titolo text-titolo-sezione font-semibold">
        {titolo}
      </figcaption>
      <p className="text-xs text-inchiostro-tenue">{etichettaY}</p>
      <Suspense
        fallback={
          <div
            aria-hidden
            className="animate-pulse rounded-lg bg-crema-scuro/50"
            style={{ height: altezza }}
          />
        }
      >
        <Disegno {...disegno} altezza={altezza} />
      </Suspense>
      {haBanda && (
        <p className="text-xs text-inchiostro-tenue">
          La fascia colorata intorno alla linea è il margine d&apos;errore.
        </p>
      )}
      {nota && <p className="text-sm text-inchiostro-tenue">{nota}</p>}
    </figure>
  );
}
