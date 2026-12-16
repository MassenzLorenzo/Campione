"""Percorso 1–8 di un test: lo step più avanzato raggiunto (APP-02)."""

from pydantic import BaseModel, Field


class StepInput(BaseModel):
    step: int = Field(ge=1, le=8, description="Step raggiunto con Avanti")
