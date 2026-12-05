"""Goldens: test inputs + expected results stored as JSON, so QA can add cases without code.

File format: a JSON list of objects. Every object needs a unique "id". Add
"smoke": true to include a case in the fast PR run; nightly/full runs use all cases.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest


def load_goldens(path: str | Path, eval_set: str = "full") -> list[dict]:
    items = json.loads(Path(path).read_text(encoding="utf-8"))
    ids = [g["id"] for g in items]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        raise ValueError(f"{path}: duplicate golden ids {sorted(dupes)}")
    if eval_set == "smoke":
        items = [g for g in items if g.get("smoke")]
    return items


def golden_params(path: str | Path, eval_set: str) -> list:
    """For @pytest.mark.parametrize: one param per golden, using its id as the test id."""
    return [pytest.param(g, id=g["id"]) for g in load_goldens(path, eval_set)]
