from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class QuestionOption:
    text: str
    correct: bool

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "QuestionOption":
        text = str(data.get("text", "")).strip()
        if not text:
            raise ValueError("Cada alternativa precisa ter texto.")
        correct = bool(data.get("correct", False))
        return cls(text=text, correct=correct)


@dataclass(frozen=True, slots=True)
class Question:
    id: str
    question: str
    options: tuple[QuestionOption, ...]
    explanation: str
    service: str
    difficulty: str
    category: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Question":
        question_id = str(data.get("id", "")).strip()
        if not question_id:
            raise ValueError("Cada pergunta precisa de um campo 'id'.")

        prompt = str(data.get("question", "")).strip()
        if not prompt:
            raise ValueError(f"A pergunta '{question_id}' nao possui enunciado.")

        raw_options = data.get("options", [])
        if not isinstance(raw_options, list) or len(raw_options) != 4:
            raise ValueError(
                f"A pergunta '{question_id}' precisa ter exatamente 4 alternativas."
            )

        options = tuple(QuestionOption.from_dict(item) for item in raw_options)
        correct_count = sum(option.correct for option in options)
        if correct_count != 1:
            raise ValueError(
                f"A pergunta '{question_id}' precisa ter exatamente uma alternativa correta."
            )

        explanation = str(data.get("explanation", "")).strip()
        if not explanation:
            raise ValueError(f"A pergunta '{question_id}' nao possui explicacao.")

        service = str(data.get("service", "")).strip()
        if not service:
            raise ValueError(f"A pergunta '{question_id}' nao possui servico relacionado.")

        difficulty = str(data.get("difficulty", "")).strip()
        if not difficulty:
            raise ValueError(f"A pergunta '{question_id}' nao possui nivel de dificuldade.")

        category = str(data.get("category", "")).strip()
        if not category:
            raise ValueError(f"A pergunta '{question_id}' nao possui categoria.")

        return cls(
            id=question_id,
            question=prompt,
            options=options,
            explanation=explanation,
            service=service,
            difficulty=difficulty,
            category=category,
        )
