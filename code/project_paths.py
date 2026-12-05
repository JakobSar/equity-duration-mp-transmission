from __future__ import annotations

import os
from pathlib import Path

# Central project data root:
_REPO_DIR = Path(__file__).resolve().parent
_DEFAULT_BASE_DIR = _REPO_DIR.parent / "data"

BASE_DIR = Path(os.getenv("PROJECT_DATA_DIR", str(_DEFAULT_BASE_DIR))).expanduser().resolve()
DATA_DIR = BASE_DIR / "intermediate"
CACHE_DATA_DIR = BASE_DIR / "cache"
GRAPH_DIR = BASE_DIR / "graphs"
TABLE_DIR = BASE_DIR / "tables"

# Keep parity with notebook setup behavior.
DATA_DIR.mkdir(parents=True, exist_ok=True)
CACHE_DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Frozen sample end for everything that goes into the paper.
#
# Index returns, the net-payout duration and both regression notebooks must
# produce identical numbers on every run, so they cut the sample here instead
# of at "today". Only the dashboard export uses a moving end date, because it
# is meant to show the current universe.
#
# Raising this value re-dates every result in the paper: change it only
# deliberately, and re-run Euro500_IndexReturns -> EQDuration_NetPayout ->
# the regressions as one block afterwards.
# ---------------------------------------------------------------------------
import pandas as _pd

PAPER_SAMPLE_END = _pd.Timestamp("2025-12-31")

# Moving end date for the dashboard only (prices arrive with a one-day lag).
DASHBOARD_SAMPLE_END = (_pd.Timestamp.today().normalize() - _pd.Timedelta(days=1)).normalize()
