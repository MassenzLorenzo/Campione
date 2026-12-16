const DEFAULT_API_URL = "http://localhost:8000";

/** Indirizzo dell'API, letto solo dal server Next.js (variabile API_URL). */
export function apiUrl(): string {
  return process.env.API_URL ?? DEFAULT_API_URL;
}
