from __future__ import annotations

import random
from dataclasses import dataclass

from src.models.question import Question, QuestionOption


def fisher_yates(items: list[object], rng: random.Random) -> list[object]:
    shuffled = items[:]
    for index in range(len(shuffled) - 1, 0, -1):
        swap_index = rng.randint(0, index)
        shuffled[index], shuffled[swap_index] = shuffled[swap_index], shuffled[index]
    return shuffled


@dataclass(slots=True)
class SessionQuestion:
    question: Question
    options: list[QuestionOption]


@dataclass(slots=True)
class AnswerRecord:
    question_id: str
    prompt: str
    service: str
    difficulty: str
    category: str
    selected_text: str
    correct_text: str
    explanation: str
    is_correct: bool


class QuizSession:
    def __init__(
        self,
        questions: list[Question],
        *,
        rng: random.Random | None = None,
        review_only: bool = False,
        mode_name: str = "simulado",
        mode_label: str = "Simulado",
    ) -> None:
        if not questions:
            raise ValueError("A sessao do quiz precisa de pelo menos uma pergunta.")

        self._rng = rng or random.Random()
        shuffled_questions = fisher_yates(questions, self._rng)
        self.questions: list[SessionQuestion] = [
            SessionQuestion(
                question=item,
                options=fisher_yates(list(item.options), self._rng),  # type: ignore[arg-type]
            )
            for item in shuffled_questions
        ]
        self.review_only = review_only
        self.mode_name = mode_name
        self.mode_label = mode_label
        self.index = 0
        self.correct_count = 0
        self.answered_records: list[AnswerRecord] = []
        self._confirmed_current = False
        self._last_answer: AnswerRecord | None = None

    @property
    def total_questions(self) -> int:
        return len(self.questions)

    @property
    def current(self) -> SessionQuestion:
        return self.questions[self.index]

    @property
    def answered_count(self) -> int:
        return len(self.answered_records)

    @property
    def error_count(self) -> int:
        return self.answered_count - self.correct_count

    @property
    def accuracy_percentage(self) -> float:
        if self.answered_count == 0:
            return 0.0
        return (self.correct_count / self.answered_count) * 100

    @property
    def is_last_question(self) -> bool:
        return self.index == self.total_questions - 1

    @property
    def is_complete(self) -> bool:
        return self.answered_count == self.total_questions and self.is_last_question and self._confirmed_current

    @property
    def can_advance(self) -> bool:
        return self._confirmed_current and not self.is_last_question

    @property
    def last_answer(self) -> AnswerRecord | None:
        return self._last_answer

    @property
    def attempt_label(self) -> str:
        if self.review_only:
            return f"Revisao de erros - {self.mode_label}"
        return self.mode_label

    def answer_current(self, selected_index: int) -> AnswerRecord:
        if self._confirmed_current:
            raise RuntimeError("A pergunta atual ja foi respondida.")

        options = self.current.options
        if selected_index < 0 or selected_index >= len(options):
            raise IndexError("Indice de alternativa invalido.")

        selected = options[selected_index]
        correct = next(option for option in options if option.correct)
        record = AnswerRecord(
            question_id=self.current.question.id,
            prompt=self.current.question.question,
            service=self.current.question.service,
            difficulty=self.current.question.difficulty,
            category=self.current.question.category,
            selected_text=selected.text,
            correct_text=correct.text,
            explanation=self.current.question.explanation,
            is_correct=selected.correct,
        )
        if record.is_correct:
            self.correct_count += 1

        self.answered_records.append(record)
        self._confirmed_current = True
        self._last_answer = record
        return record

    def next_question(self) -> bool:
        if not self._confirmed_current:
            raise RuntimeError("Nao e possivel avancar sem confirmar a resposta.")
        if self.is_last_question:
            return False

        self.index += 1
        self._confirmed_current = False
        self._last_answer = None
        return True

    def incorrect_question_ids(self) -> list[str]:
        return [item.question_id for item in self.answered_records if not item.is_correct]
