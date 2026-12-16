"""Cache delle risposte: stessa richiesta + stesso modello + stesso seed = stessa risposta.

MemoryCache vale per un processo (test, una run). FileCache salva un file JSON per chiave in
una cartella (`LLM_CACHE_DIR`), così una run ripetuta su un'altra macchina dà lo stesso
risultato senza richiamare il modello.
"""

import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from typing import Protocol

from llm.types import ChatRequest, ChatResult, Usage


class ResultCache(Protocol):
    def get(self, key: str) -> ChatResult | None: ...

    def set(self, key: str, result: ChatResult) -> None: ...


def cache_key(provider: str, model: str, request: ChatRequest) -> str:
    """Stable hash of everything that changes the answer."""
    payload = {"provider": provider, "model": model, "request": asdict(request)}
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _to_json(result: ChatResult) -> str:
    return json.dumps(asdict(result), ensure_ascii=False, sort_keys=True)


def _from_json(raw: str) -> ChatResult:
    data = json.loads(raw)
    return ChatResult(
        text=data["text"],
        model=data["model"],
        usage=Usage(**data["usage"]),
        stop_reason=data["stop_reason"],
        cached=False,
    )


class MemoryCache:
    def __init__(self) -> None:
        self._items: dict[str, str] = {}

    def get(self, key: str) -> ChatResult | None:
        raw = self._items.get(key)
        return _from_json(raw) if raw is not None else None

    def set(self, key: str, result: ChatResult) -> None:
        self._items[key] = _to_json(result)


class FileCache:
    def __init__(self, directory: Path) -> None:
        self._directory = directory
        self._directory.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        return self._directory / f"{key}.json"

    def get(self, key: str) -> ChatResult | None:
        path = self._path(key)
        return _from_json(path.read_text(encoding="utf-8")) if path.exists() else None

    def set(self, key: str, result: ChatResult) -> None:
        # Write then rename, so a crash never leaves half a file behind.
        path = self._path(key)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(_to_json(result), encoding="utf-8")
        tmp.replace(path)
