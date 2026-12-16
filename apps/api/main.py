import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import ValidationError

from config import CorsSettings, JobsSettings
from db.session import get_session_factory
from jobs.esecutore import ESECUTORI
from jobs.worker import Worker
from routers import (
    compreresti,
    health,
    margini,
    percorso,
    pricing,
    prodotto,
    review,
    run,
    target,
)

logger = logging.getLogger(__name__)


def _crea_worker(jobs: JobsSettings) -> Worker | None:
    if not jobs.jobs_attivi:
        return None
    try:
        session_factory = get_session_factory()
    except ValidationError:
        logger.warning("DATABASE_URL mancante: il worker delle simulazioni non parte")
        return None
    return Worker(
        session_factory,
        ESECUTORI,
        concorrenza=jobs.jobs_concorrenza,
        intervallo_s=jobs.jobs_intervallo_s,
    )


@asynccontextmanager
async def _lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Avvia il worker delle simulazioni insieme all'API e lo ferma con lei (MOT-03)."""
    worker = _crea_worker(JobsSettings())
    if worker is not None:
        await worker.avvia()
    try:
        yield
    finally:
        if worker is not None:
            await worker.ferma()


def create_app(cors: CorsSettings | None = None) -> FastAPI:
    app = FastAPI(title="Campione API", version="0.1.0", lifespan=_lifespan)
    _add_cors(app, cors or CorsSettings())
    app.include_router(health.router)
    app.include_router(prodotto.router)
    app.include_router(percorso.router)
    app.include_router(target.router)
    app.include_router(pricing.router)
    app.include_router(compreresti.router)
    app.include_router(margini.router)
    app.include_router(review.router)
    app.include_router(run.router)
    return app


def _add_cors(app: FastAPI, cors: CorsSettings) -> None:
    if not cors.origins and not cors.cors_origin_regex:
        return
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors.origins,
        allow_origin_regex=cors.cors_origin_regex or None,
        allow_methods=["GET", "POST", "PUT", "DELETE"],
        allow_headers=["Content-Type"],
    )


app = create_app()
