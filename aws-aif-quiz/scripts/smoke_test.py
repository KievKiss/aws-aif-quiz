from __future__ import annotations

import os
import random
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PySide6.QtWidgets import QApplication

from src.services.memory_cards import load_memory_cards
from src.services.questions import load_questions
from src.models.domains import EXAM_DOMAINS, EXAM_DURATION_SECONDS, EXAM_QUESTION_COUNT
from src.services.quiz import (
    QuizSession,
    domain_targets,
    select_exam_questions,
    select_training_questions,
)
from src.services.service_list import load_service_entries
from src.services.storage import ProgressStore
from src.ui.window import MainWindow


def main() -> int:
    simulado_questions = load_questions(ROOT / "questions.json", minimum_count=80)
    fixation_questions = load_questions(ROOT / "fixation_questions.json", minimum_count=24)
    memory_cards = load_memory_cards(ROOT / "service_memory_cards.json")
    service_entries = load_service_entries(ROOT / "service_list.json")

    assert len(simulado_questions) >= 80
    assert len(fixation_questions) >= 24
    assert len(memory_cards) >= 1
    assert len(service_entries) >= 1
    assert all(question.domain in EXAM_DOMAINS for question in simulado_questions)

    targets = domain_targets(EXAM_QUESTION_COUNT)
    assert sum(targets.values()) == EXAM_QUESTION_COUNT
    # Banco equilibrado: cada dominio com pelo menos 3 simulados de questoes.
    for number, target in targets.items():
        available = sum(1 for question in simulado_questions if question.domain == number)
        assert available >= 3 * target, (number, available, target)

    # Treino por dominio: filtra, respeita o tamanho e divide entre os dominios.
    only_d4 = select_training_questions(simulado_questions, [4], count=10, rng=random.Random(3))
    assert len(only_d4) == 10 and all(question.domain == 4 for question in only_d4)
    mixed = select_training_questions(simulado_questions, [2, 3], count=20, rng=random.Random(4))
    assert len(mixed) == 20 and len({question.id for question in mixed}) == 20
    assert sum(1 for question in mixed if question.domain == 2) == 10
    all_d5 = select_training_questions(simulado_questions, [5], count=None)
    assert len(all_d5) == sum(1 for question in simulado_questions if question.domain == 5)
    for seed in range(20):
        sample = select_exam_questions(simulado_questions, rng=random.Random(seed))
        assert len(sample) == EXAM_QUESTION_COUNT
        assert len({question.id for question in sample}) == EXAM_QUESTION_COUNT

    session_a = QuizSession(
        simulado_questions[:10],
        rng=random.Random(1),
        mode_name="simulado",
        mode_label="Simulado",
    )
    order_a = [item.question.id for item in session_a.questions]
    session_b = QuizSession(
        simulado_questions[:10],
        rng=random.Random(2),
        mode_name="simulado",
        mode_label="Simulado",
    )
    order_b = [item.question.id for item in session_b.questions]
    assert order_a != order_b

    record = session_a.answer_current(0)
    assert record.correct_text
    assert session_a.answered_count == 1
    if not session_a.is_last_question:
        session_a.next_question()

    temp_progress = ROOT / "smoke-progress.json"
    if temp_progress.exists():
        temp_progress.unlink()
    store = ProgressStore(path=temp_progress)
    store.record_attempt(session_a)
    assert store.summary()["total_quizzes"] >= 1
    assert store.mode_summary("simulado")["total_quizzes"] >= 1

    app = QApplication.instance() or QApplication([])
    window = MainWindow(
        simulado_questions=simulado_questions,
        fixation_questions=fixation_questions,
        memory_cards=memory_cards,
        service_entries=service_entries,
        store=store,
    )
    assert window.windowTitle() == "Quiz AWS AI Practitioner - AIF-C01 V2"
    window.show_service_list()
    window.service_list_page.search_input.setText("kendra")
    window.service_list_page.filter_entries("kendra")
    window.show_memory_cards()
    window.memory_cards_page.search_input.setText("kendra")
    window.memory_cards_page.filter_cards("kendra")
    window.start_fixacao()
    assert window.session is not None
    assert window.session.mode_name == "fixacao"
    assert not window.session.exam_mode
    assert window.quiz_page.timer_label.isHidden()

    # Simulado no formato oficial: 65 questoes sorteadas, 90 minutos, sem feedback.
    window.start_simulado()
    exam = window.session
    assert exam is not None and exam.exam_mode
    assert exam.total_questions == EXAM_QUESTION_COUNT
    assert len({item.question.id for item in exam.questions}) == EXAM_QUESTION_COUNT
    assert window.remaining_seconds == EXAM_DURATION_SECONDS
    assert window.exam_timer.isActive()
    window.quiz_page.option_buttons[0].setChecked(True)
    window.confirm_answer()
    assert exam.answered_count == 1 and exam.index == 1
    assert window.quiz_page.explanation_browser.isHidden()
    window.handle_exam_timeout(notify=False)
    assert exam.timed_out and exam.answered_count == EXAM_QUESTION_COUNT
    assert not window.exam_timer.isActive()
    assert window.stack.currentWidget() is window.results_page
    breakdown = exam.domain_breakdown()
    assert sum(total for _, _, total in breakdown) == EXAM_QUESTION_COUNT
    assert {number for number, _, _ in breakdown} == set(EXAM_DOMAINS)
    assert "Fundamentos de IA generativa" in window.results_page.domain_browser.toPlainText()
    assert store.summary()["domain_performance"]

    # Treino: escolhe dominios, corrige a cada questao e mostra a explicacao.
    window.return_to_menu()
    window.show_training_setup()
    assert window.stack.currentWidget() is window.training_page
    assert window._weakest_domain() in EXAM_DOMAINS
    window.training_page.set_all_checked(False)
    assert not window.training_page.start_button.isEnabled()
    window.training_page.domain_checks[4].setChecked(True)
    window.training_page.size_combo.setCurrentIndex(0)  # 10 questoes
    assert window.training_page.start_button.isEnabled()
    window.start_treino()
    training = window.session
    assert training is not None and training.mode_name == "treino"
    assert not training.exam_mode and training.total_questions == 10
    assert all(item.question.domain == 4 for item in training.questions)
    assert window.quiz_page.timer_label.isHidden()
    window.quiz_page.option_buttons[0].setChecked(True)
    window.confirm_answer()
    assert not window.quiz_page.explanation_browser.isHidden()
    while not training.is_complete:
        if training.can_advance:
            window.go_to_next_question()
        window.quiz_page.option_buttons[1].setChecked(True)
        window.confirm_answer()
    window.go_to_next_question()
    assert window.stack.currentWidget() is window.results_page
    assert store.mode_summary("treino")["total_quizzes"] == 1
    if training.incorrect_question_ids():
        window.start_review_session()
        assert window.session.review_only
        assert all(item.question.domain == 4 for item in window.session.questions)
    window.restart_mode_from_results()
    assert window.session.mode_name == "treino" and window.session.total_questions == 10
    window.close()

    temp_progress.unlink(missing_ok=True)
    print("Smoke test concluido com sucesso.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
