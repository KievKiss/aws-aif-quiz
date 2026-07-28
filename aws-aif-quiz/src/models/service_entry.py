from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ServiceEntry:
    service: str
    description: str
    cue: str
    category: str
    difficulty: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ServiceEntry":
        service = str(data.get("service", "")).strip()
        description = str(data.get("description", "")).strip()
        cue = str(data.get("cue", "")).strip() or description
        category = str(data.get("category", "")).strip() or "Consulta rapida"
        difficulty = str(data.get("difficulty", "")).strip() or "Referencia"

        if not service:
            raise ValueError("Cada item da lista precisa ter um servico.")
        if not description:
            raise ValueError(f"O item '{service}' precisa ter uma descricao.")

        return cls(
            service=service,
            description=description,
            cue=cue,
            category=category,
            difficulty=difficulty,
        )
