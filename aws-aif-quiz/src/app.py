from __future__ import annotations

import argparse
import sys

from PySide6.QtCore import QTimer
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QMessageBox

from src.services.memory_cards import load_memory_cards
from src.services.questions import load_questions
from src.services.service_list import load_service_entries
from src.services.storage import ProgressStore
from src.ui.window import MainWindow
from src.utils.resources import resource_path


def main() -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--self-test", action="store_true")
    args, qt_args = parser.parse_known_args(sys.argv[1:])

    app = QApplication([sys.argv[0], *qt_args])
    app.setApplicationName("AWS-AIF-Quiz-V2")
    app.setOrganizationName("OpenAI")
    app.setStyle("Fusion")
    app.setFont(QFont("Segoe UI", 10))

    try:
        simulado_questions = load_questions(resource_path("questions.json"), minimum_count=80)
        fixation_questions = load_questions(
            resource_path("fixation_questions.json"),
            minimum_count=24,
        )
        memory_cards = load_memory_cards(resource_path("service_memory_cards.json"))
        service_entries = load_service_entries(resource_path("service_list.json"))
        store = ProgressStore()
    except Exception as exc:  # pragma: no cover - UI fallback
        QMessageBox.critical(
            None,
            "Falha ao iniciar",
            "Nao foi possivel carregar os dados do quiz.\n\n"
            f"Detalhes: {exc}",
        )
        return 1

    window = MainWindow(
        simulado_questions=simulado_questions,
        fixation_questions=fixation_questions,
        memory_cards=memory_cards,
        service_entries=service_entries,
        store=store,
    )
    window.show()
    if args.self_test:
        QTimer.singleShot(1200, window.close)
        QTimer.singleShot(1400, app.quit)
    return app.exec()
