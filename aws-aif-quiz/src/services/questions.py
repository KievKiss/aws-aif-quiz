from __future__ import annotations

import json
from pathlib import Path

from src.models.question import Question


def load_questions(path: Path, *, minimum_count: int = 1) -> list[Question]:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo de perguntas nao encontrado: {path}")

    with path.open("r", encoding="utf-8") as handle:
        raw_data = json.load(handle)

    if isinstance(raw_data, dict):
        raw_questions = raw_data.get("questions")
    else:
        raw_questions = raw_data

    if not isinstance(raw_questions, list):
        raise ValueError("O arquivo questions.json precisa conter uma lista de perguntas.")

    questions = [Question.from_dict(item) for item in raw_questions]
    if len(questions) < minimum_count:
        raise ValueError(
            f"O arquivo de perguntas precisa ter pelo menos {minimum_count} perguntas."
        )

    ids = [question.id for question in questions]
    duplicate_ids = sorted({item for item in ids if ids.count(item) > 1})
    if duplicate_ids:
        raise ValueError(f"IDs de perguntas duplicados: {', '.join(duplicate_ids)}")

    return questions
