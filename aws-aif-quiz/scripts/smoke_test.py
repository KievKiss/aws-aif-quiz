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
from src.services.quiz import QuizSession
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
    window.close()

    temp_progress.unlink(missing_ok=True)
    print("Smoke test concluido com sucesso.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
