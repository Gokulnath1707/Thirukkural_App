"""Backend import adapter for the shared Alagiduthal parser."""

import importlib.util
from pathlib import Path

SHARED_PARSER = Path(__file__).resolve().parents[1] / "alagiduthal_parser.py"
SPEC = importlib.util.spec_from_file_location(
    "shared_alagiduthal_parser",
    SHARED_PARSER,
)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load shared parser from {SHARED_PARSER}")

shared_parser = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(shared_parser)

analyze = shared_parser.analyze
