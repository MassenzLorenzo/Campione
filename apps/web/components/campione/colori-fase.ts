import type { Fase } from "@/lib/percorso";

// Classi scritte per intero: Tailwind genera solo quelle che trova nel codice.

export const TESTO_FASE: Record<Fase, string> = {
  prepara: "text-fase-prepara",
  simula: "text-fase-simula",
  verifica: "text-fase-verifica",
  decidi: "text-fase-decidi",
};

export const SFONDO_FASE: Record<Fase, string> = {
  prepara: "bg-fase-prepara",
  simula: "bg-fase-simula",
  verifica: "bg-fase-verifica",
  decidi: "bg-fase-decidi",
};

export const BORDO_FASE: Record<Fase, string> = {
  prepara: "border-fase-prepara",
  simula: "border-fase-simula",
  verifica: "border-fase-verifica",
  decidi: "border-fase-decidi",
};
