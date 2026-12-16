from fastapi import FastAPI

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

app = FastAPI(title="Campione API", version="0.1.0")
app.include_router(health.router)
app.include_router(prodotto.router)
app.include_router(percorso.router)
app.include_router(target.router)
app.include_router(pricing.router)
app.include_router(compreresti.router)
app.include_router(margini.router)
app.include_router(review.router)
app.include_router(run.router)
