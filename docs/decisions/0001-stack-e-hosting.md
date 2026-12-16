# 0001 · Stack e hosting del prototipo

- **Data:** 2026-12-09
- **Stato:** proposta
- **Chi decide:** team Campione, al primo planning

## Contesto
Prototipo in 4 settimane, team di dimensione variabile, budget quasi zero, dati in UE. Il motore di simulazione usa librerie Python (metodo SSR di PyMC Labs, embedding, statistica).

## Opzioni considerate
1. **FastAPI + Next.js**: Python dove servono i modelli, React per un'interfaccia da beta pubblica.
2. Solo Python con Streamlit: più veloce all'inizio, ma da rifare per una beta.
3. Solo TypeScript: perde l'ecosistema Python del motore.

## Decisione
Opzione 1, in un monorepo:
- `apps/web`: Next.js (App Router) + TypeScript + Tailwind, componenti shadcn/ui, grafici con Recharts. Hosting su Vercel, funzioni in regione UE.
- `apps/api`: FastAPI, Python 3.12, gestione pacchetti con uv, SQLAlchemy 2 + Alembic, Pydantic. Hosting su Railway in regione UE (sostituito dall'ADR 0008: l'API gira sul VPS di Lorenzo).
- Database: Postgres gestito con piano gratuito in UE (Neon o Supabase, da fissare in INF-03).
- Simulazioni lunghe: tabella dei job e worker nello stesso servizio API. Niente Redis o code esterne finché non serve.
- Modelli: un solo modulo `llm` con provider configurabile (MOT-01).

## Conseguenze
- Due linguaggi: chi lavora al frontend non deve toccare il motore e viceversa, il contratto è l'OpenAPI.
- Da rivedere se le run superano i 10 minuti o se servono più worker: allora una coda vera.
