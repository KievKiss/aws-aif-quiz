from __future__ import annotations

import random
from dataclasses import dataclass

from src.models.domains import EXAM_DOMAINS, EXAM_QUESTION_COUNT
from src.models.question import Question, QuestionOption

UNANSWERED_TEXT = "(nao respondida)"


def fisher_yates(items: list[object], rng: random.Random) -> list[object]:
    shuffled = items[:]
    for index in range(len(shuffled) - 1, 0, -1):
        swap_index = rng.randint(0, index)
        shuffled[index], shuffled[swap_index] = shuffled[swap_index], shuffled[index]
    return shuffled


def domain_targets(total: int) -> dict[int, int]:
    """Quantidade de questoes por dominio proporcional aos pesos oficiais."""
    raw = {number: total * domain.weight / 100 for number, domain in EXAM_DOMAINS.items()}
    targets = {number: int(value) for number, value in raw.items()}
    remaining = total - sum(targets.values())
    by_fraction = sorted(raw, key=lambda number: raw[number] - targets[number], reverse=True)
    for number in by_fraction[:remaining]:
        targets[number] += 1
    return targets


def select_exam_questions(
    questions: list[Question],
    *,
    total: int = EXAM_QUESTION_COUNT,
    rng: random.Random | None = None,
) -> list[Question]:
    """Sorteia `total` questoes respeitando, quando possivel, o peso de cada dominio.

    Se algum dominio tiver menos questoes que a meta, as vagas restantes sao
    preenchidas com questoes sorteadas dos demais dominios.
    """
    rng = rng or random.Random()
    if len(questions) <= total:
        return list(questions)

    pools: dict[int, list[Question]] = {}
    for question in questions:
        pools.setdefault(question.domain, []).append(question)
    for number in pools:
        pools[number] = fisher_yates(pools[number], rng)  # type: ignore[assignment]

    selected: list[Question] = []
    for number, target in domain_targets(total).items():
        pool = pools.get(number, [])
        selected.extend(pool[:target])
        pools[number] = pool[target:]

    leftovers = fisher_yates([item for pool in pools.values() for item in pool], rng)
    selected.extend(leftovers[: total - len(selected)])  # type: ignore[arg-type]
    return selected


def select_training_questions(
    questions: list[Question],
    domains: set[int] | list[int] | tuple[int, ...],
    *,
    count: int | None = None,
    rng: random.Random | None = None,
) -> list[Question]:
    """Filtra as questoes dos dominios escolhidos e sorteia ate `count` delas.

    Com varios dominios, as vagas sao divididas de forma equilibrada entre eles
    para que um dominio com banco maior nao tome o treino inteiro.
    """
    rng = rng or random.Random()
    wanted = set(domains)
    pools: dict[int, list[Question]] = {}
    for question in questions:
        if question.domain in wanted:
            pools.setdefault(question.domain, []).append(question)
    for number in pools:
        pools[number] = fisher_yates(pools[number], rng)  # type: ignore[assignment]

    available = sum(len(pool) for pool in pools.values())
    if count is None or count >= available:
        return [item for number in sorted(pools) for item in pools[number]]

    # Distribui em rodizio: um de cada dominio por vez, ate completar `count`.
    selected: list[Question] = []
    order = sorted(pools)
    cursor = {number: 0 for number in order}
    while len(selected) < count:
        for number in order:
            if len(selected) >= count:
                break
            if cursor[number] < len(pools[number]):
                selected.append(pools[number][cursor[number]])
                cursor[number] += 1
    return selected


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
    domain: int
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
        exam_mode: bool = False,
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
        # No modo prova o feedback so aparece no resultado final, como na AIF-C01.
        self.exam_mode = exam_mode
        self.timed_out = False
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
            domain=self.current.question.domain,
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

    def finish_unanswered(self) -> None:
        """Encerra a sessao (ex.: tempo esgotado) contando as restantes como erradas."""
        start = self.index if not self._confirmed_current else self.index + 1
        for item in self.questions[start:]:
            correct = next(option for option in item.options if option.correct)
            self.answered_records.append(
                AnswerRecord(
                    question_id=item.question.id,
                    prompt=item.question.question,
                    service=item.question.service,
                    difficulty=item.question.difficulty,
                    category=item.question.category,
                    domain=item.question.domain,
                    selected_text=UNANSWERED_TEXT,
                    correct_text=correct.text,
                    explanation=item.question.explanation,
                    is_correct=False,
                )
            )
        self.index = self.total_questions - 1
        self._confirmed_current = True
        self._last_answer = None

    def domain_breakdown(self) -> list[tuple[int, int, int]]:
        """Lista (dominio, acertos, total) dos dominios presentes na sessao."""
        totals: dict[int, list[int]] = {}
        for record in self.answered_records:
            entry = totals.setdefault(record.domain, [0, 0])
            entry[1] += 1
            if record.is_correct:
                entry[0] += 1
        return [(number, *totals[number]) for number in sorted(totals)]

    def incorrect_question_ids(self) -> list[str]:
        return [item.question_id for item in self.answered_records if not item.is_correct]
