#!/usr/bin/env python3
"""Backward-compatible launcher for the ProvSci product workbench.

Prefer ``provsci app`` after ``pip install -e .``. This script remains for
``scripts/start_product_app.sh`` and older docs.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from provsci.product_app import ProductHandler, main, serve_product_app

__all__ = ["ProductHandler", "main", "serve_product_app"]


if __name__ == "__main__":
    raise SystemExit(main())
