"""Rule 2 of docs/architettura.md: only llm/providers/ talks to provider SDKs."""

import re
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[2]
ALLOWED = (API_DIR / "llm" / "providers", API_DIR / "tests" / "llm")
SKIPPED_PARTS = {".venv", "__pycache__", "notebooks"}
PROVIDER_SDKS = ("anthropic", "openai", "mistralai", "google.genai", "google.generativeai")
IMPORT = re.compile(
    r"^\s*(?:import|from)\s+(" + "|".join(re.escape(s) for s in PROVIDER_SDKS) + r")\b",
    re.MULTILINE,
)


def _python_files() -> list[Path]:
    return [
        path
        for path in API_DIR.rglob("*.py")
        if not SKIPPED_PARTS.intersection(path.relative_to(API_DIR).parts)
    ]


def test_no_module_outside_llm_imports_a_provider_sdk() -> None:
    offenders = [
        str(path.relative_to(API_DIR))
        for path in _python_files()
        if not any(path.is_relative_to(allowed) for allowed in ALLOWED)
        and IMPORT.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_the_guard_sees_the_anthropic_provider() -> None:
    provider = API_DIR / "llm" / "providers" / "anthropic.py"
    assert IMPORT.search(provider.read_text(encoding="utf-8"))
