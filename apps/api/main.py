from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import CorsSettings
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


def create_app(cors: CorsSettings | None = None) -> FastAPI:
    app = FastAPI(title="Campione API", version="0.1.0")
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
