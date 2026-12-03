"""A chunk is kept only when it is valid on the date you ask."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['clockrag']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import clockrag

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, as_of):
    chunks = []
    clockrag.add_chunk(chunks, "renews in March", 20260101, 20260331)
    hits = clockrag.query(chunks, as_of, ["march"])
    if not hits:
        return _refuse("not valid")
    return _keep(directory, hits[0]["text"])
