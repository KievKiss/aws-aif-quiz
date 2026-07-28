from __future__ import annotations

import json
from pathlib import Path

from src.models.service_entry import ServiceEntry


def load_service_entries(path: Path) -> list[ServiceEntry]:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo de lista de servicos nao encontrado: {path}")

    with path.open("r", encoding="utf-8") as handle:
        raw_data = json.load(handle)

    if not isinstance(raw_data, list):
        raise ValueError("O arquivo de servicos precisa conter uma lista.")

    entries = [ServiceEntry.from_dict(item) for item in raw_data]
    if not entries:
        raise ValueError("O arquivo de servicos precisa ter pelo menos um item.")
    return entries
