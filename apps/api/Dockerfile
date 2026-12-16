# Immagine dell'API per Railway (INF-04). Si costruisce da apps/api:
#   docker build -t campione-api .
#   docker run --rm -p 8000:8000 -e DATABASE_URL=... campione-api
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PYTHONUNBUFFERED=1

# Prima le dipendenze (solo produzione, versioni esatte di uv.lock), poi il codice:
# se cambia solo il codice, Docker riusa lo strato delle dipendenze.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

COPY . .
ENV PATH="/app/.venv/bin:$PATH"

# Railway passa la porta in PORT. Le migrazioni girano a ogni avvio: se falliscono,
# l'API non parte e Railway tiene online la versione precedente.
EXPOSE 8000
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000} --proxy-headers --forwarded-allow-ips='*'"]
