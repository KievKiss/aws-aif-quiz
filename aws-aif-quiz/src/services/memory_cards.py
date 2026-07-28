from __future__ import annotations

import json
from pathlib import Path

from src.models.memory_card import MemoryCard


def load_memory_cards(path: Path) -> list[MemoryCard]:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo de cards nao encontrado: {path}")

    with path.open("r", encoding="utf-8") as handle:
        raw_data = json.load(handle)

    if not isinstance(raw_data, list):
        raise ValueError("O arquivo de cards precisa conter uma lista.")

    cards = [MemoryCard.from_dict(item) for item in raw_data]
    if not cards:
        raise ValueError("O arquivo de cards precisa ter pelo menos um item.")
    return cards
