const DEFAULT_API_URL = "http://localhost:8000";
const HEALTH_TIMEOUT_MS = 3000;

export type ApiHealth = "ok" | "non-raggiungibile";

function apiUrl(): string {
  return process.env.API_URL ?? DEFAULT_API_URL;
}

function isHealthyBody(body: unknown): boolean {
  return typeof body === "object" && body !== null && "status" in body && body.status === "ok";
}

/** Chiama GET /health dell'API. Non lancia mai: un errore di rete vale "non-raggiungibile". */
export async function getApiHealth(): Promise<ApiHealth> {
  try {
    const response = await fetch(`${apiUrl()}/health`, {
      cache: "no-store",
      signal: AbortSignal.timeout(HEALTH_TIMEOUT_MS),
    });
    if (!response.ok) return "non-raggiungibile";
    const body: unknown = await response.json();
    return isHealthyBody(body) ? "ok" : "non-raggiungibile";
  } catch {
    return "non-raggiungibile";
  }
}
