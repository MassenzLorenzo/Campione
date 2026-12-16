"""Scrive lo schema OpenAPI dell'API nel file che apps/web usa per generare i tipi.

Uso, dalla cartella apps/api:  uv run python -m scripts.esporta_openapi
"""

import json
from pathlib import Path
from typing import Any

from main import app

OPENAPI_PATH = Path(__file__).resolve().parents[2] / "web" / "lib" / "api" / "openapi.json"


def render_openapi(schema: dict[str, Any]) -> str:
    """Testo stabile del file: stesso schema, stesso file, byte per byte."""
    return json.dumps(schema, indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    OPENAPI_PATH.parent.mkdir(parents=True, exist_ok=True)
    OPENAPI_PATH.write_text(render_openapi(app.openapi()), encoding="utf-8", newline="\n")
    print(f"Scritto {OPENAPI_PATH}")


if __name__ == "__main__":
    main()
