from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class MemoryCard:
    service: str
    title: str
    story: str
    bullet_points: tuple[str, ...]
    note: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "MemoryCard":
        service = str(data.get("service", "")).strip()
        title = str(data.get("title", "")).strip()
        story = str(data.get("story", "")).strip()
        note = str(data.get("note", "")).strip()
        raw_points = data.get("bullet_points", [])

        if not service:
            raise ValueError("Cada card precisa ter um servico.")
        if not title:
            raise ValueError(f"O card de '{service}' precisa ter um titulo.")
        if not story:
            raise ValueError(f"O card de '{service}' precisa ter uma historia.")
        if not note:
            raise ValueError(f"O card de '{service}' precisa ter uma observacao final.")
        if not isinstance(raw_points, list) or not raw_points:
            raise ValueError(f"O card de '{service}' precisa ter ao menos um bullet point.")

        points = tuple(str(item).strip() for item in raw_points if str(item).strip())
        if not points:
            raise ValueError(f"O card de '{service}' precisa ter bullet points validos.")

        return cls(
            service=service,
            title=title,
            story=story,
            bullet_points=points,
            note=note,
        )
