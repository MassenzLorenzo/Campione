"""Risposta comune degli endpoint del contratto non ancora implementati (CTR-01)."""

from fastapi import HTTPException, status

NOT_IMPLEMENTED_RESPONSE: dict[int | str, dict[str, str]] = {
    status.HTTP_501_NOT_IMPLEMENTED: {"description": "Non ancora disponibile"}
}


def not_implemented(issue: str) -> HTTPException:
    """Errore 501 che dice quale issue implementerà l'endpoint."""
    return HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail=f"Non ancora disponibile: arriva con {issue}.",
    )
