#!/usr/bin/env python3
"""Portable wrapper for the bundled CNPGP CLI source."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cnpgp.cli import main  # noqa: E402

raise SystemExit(main())
