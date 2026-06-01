from __future__ import annotations

import json
import os
from pathlib import Path


def get_codex_home() -> Path:
    return Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))


def load_codex_auth() -> dict:
    path = get_codex_home() / "auth.json"

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)
