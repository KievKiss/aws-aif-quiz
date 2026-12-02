from __future__ import annotations

import unicodedata
from html import escape

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QStackedWidget,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from src.models.domains import (
    EXAM_DOMAINS,
    EXAM_DURATION_SECONDS,
    EXAM_PASS_PERCENT,
    EXAM_QUESTION_COUNT,
    domain_label,
)
from src.models.memory_card import MemoryCard
from src.models.question import Question
from src.models.service_entry import ServiceEntry
from src.services.quiz import (
    UNANSWERED_TEXT,
    QuizSession,
    select_exam_questions,
    select_training_questions,
)
from src.services.storage import ProgressStore


OPTION_LETTERS = ["A", "B", "C", "D"]
MODE_LABELS = {"simulado": "Simulado", "treino": "Treino", "fixacao": "Fixacao"}
# Opcoes de tamanho do treino (None = todas as questoes dos dominios escolhidos).
TRAINING_SIZES: list[tuple[str, int | None]] = [
    ("10 questoes", 10),
    ("20 questoes", 20),
    ("30 questoes", 30),
    ("Todas as questoes", None),
]

PANEL_STYLE = """
QFrame {
    background: #111c2e;
    border: 1px solid #23324a;
    border-radius: 18px;
}
"""

STAT_STYLE = """
QFrame {
    background: #0f172a;
    border: 1px solid #243449;
    border-radius: 16px;
}
"""

OPTION_BASE_STYLE = """
QFrame {
    border: 1px solid #334155;
    border-radius: 10px;
    background: #101a2b;
}
QFrame:hover {
    border-color: #60a5fa;
}
"""

OPTION_CORRECT_STYLE = """
QFrame {
    border: 2px solid #22c55e;
    border-radius: 10px;
    background: #052e1a;
}
"""

OPTION_WRONG_STYLE = """
QFrame {
    border: 2px solid #ef4444;
    border-radius: 10px;
    background: #3b0b12;
}
"""

PRIMARY_BUTTON_STYLE = """
QPushButton {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 15px;
    font-weight: 800;
    padding: 14px 18px;
}
QPushButton:hover {
    background: #1d4ed8;
}
QPushButton:disabled {
    background: #64748b;
}
"""

FIXATION_BUTTON_STYLE = """
QPushButton {
    background: #0f766e;
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 15px;
    font-weight: 800;
    padding: 14px 18px;
}
QPushButton:hover {
    background: #0f5f59;
}
QPushButton:disabled {
    background: #64748b;
}
"""

MEMORY_BUTTON_STYLE = """
QPushButton {
    background: #c2410c;
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 15px;
    font-weight: 800;
    padding: 14px 18px;
}
QPushButton:hover {
    background: #9a3412;
}
"""

TRAINING_BUTTON_STYLE = """
QPushButton {
    background: #7c3aed;
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 15px;
    font-weight: 800;
    padding: 14px 18px;
}
QPushButton:hover {
    background: #6d28d9;
}
QPushButton:disabled {
    background: #64748b;
}
"""

SERVICE_LIST_BUTTON_STYLE = """
QPushButton {
    background: #334155;
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 15px;
    font-weight: 800;
    padding: 14px 18px;
}
QPushButton:hover {
    background: #475569;
}
QPushButton:disabled {
    background: #64748b;
}
"""

SECONDARY_BUTTON_STYLE = """
QPushButton {
    background: #0f172a;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 12px;
    font-size: 14px;
    font-weight: 700;
    padding: 12px 16px;
}
QPushButton:hover {
    border-color: #60a5fa;
    background: #111827;
}
"""


def normalize_text(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value.lower())
    return "".join(char for char in normalized if not unicodedata.combining(char))


def service_sort_key(value: str) -> str:
    short_value = value.replace("Amazon ", "").replace("AWS ", "").strip()
    return normalize_text(short_value)


def create_search_icon() -> QIcon:
    pixmap = QPixmap(18, 18)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor("#94a3b8"), 2)
    painter.setPen(pen)
    painter.drawEllipse(2, 2, 9, 9)
    painter.drawLine(10, 10, 15, 15)
    painter.end()

    return QIcon(pixmap)


class OptionCard(QFrame):
    clicked = Signal()

    def __init__(self) -> None:
        super().__init__()
        self.setStyleSheet(OPTION_BASE_STYLE)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(10)

        self.radio = QRadioButton()
        self.radio.setCursor(Qt.CursorShape.PointingHandCursor)
        self.label = QLabel()
        self.label.setWordWrap(True)
        self.label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.label.setStyleSheet("font-size: 14px; color: #e5e7eb;")

        layout.addWidget(self.radio, alignment=Qt.AlignmentFlag.AlignTop)
        layout.addWidget(self.label, stretch=1)

    def mousePressEvent(self, event) -> None:  # pragma: no cover - UI interaction
        self.radio.setChecked(True)
        self.clicked.emit()
        super().mousePressEvent(event)

    def set_text(self, text: str) -> None:
        self.label.setText(text)

    def set_enabled(self, enabled: bool) -> None:
        self.radio.setEnabled(enabled)
        self.label.setEnabled(enabled)
        self.setEnabled(enabled)

    def set_checked(self, checked: bool) -> None:
        self.radio.setChecked(checked)

    def apply_state_style(self, style: str) -> None:
        self.setStyleSheet(style)


class SummaryCard(QFrame):
    def __init__(self, title: str) -> None:
        super().__init__()
        self.setStyleSheet(STAT_STYLE)
        self.setMinimumHeight(118)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(8)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 13px; font-weight: 800; color: #93c5fd;")
        layout.addWidget(title_label)

        self.body_label = QLabel()
        self.body_label.setWordWrap(True)
        self.body_label.setStyleSheet("font-size: 14px; color: #dbeafe;")
        layout.addWidget(self.body_label)

    def set_body(self, text: str) -> None:
        self.body_label.setText(text)


class MemoryCardWidget(QFrame):
    def __init__(self, card: MemoryCard) -> None:
        super().__init__()
        self.card = card
        self.search_blob = normalize_text(
            " ".join(
                [
                    card.service,
                    card.title,
                    card.story,
                    card.note,
                    *card.bullet_points,
                ]
            )
        )
        self.setStyleSheet(
            "QFrame { background: #101826; border: 1px solid #253247; border-radius: 18px; }"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 18)
        layout.setSpacing(12)

        header_row = QHBoxLayout()
        header_row.setSpacing(14)

        accent = QFrame()
        accent.setFixedWidth(6)
        accent.setStyleSheet(
            "QFrame { background: #c2410c; border: none; border-radius: 3px; }"
        )
        header_row.addWidget(accent)

        header_texts = QVBoxLayout()
        header_texts.setContentsMargins(0, 0, 0, 0)
        header_texts.setSpacing(6)

        service_label = QLabel(card.service)
        service_label.setStyleSheet("font-size: 20px; font-weight: 900; color: #fdba74;")
        service_label.setWordWrap(True)
        header_texts.addWidget(service_label)

        title_label = QLabel(card.title)
        title_label.setStyleSheet("font-size: 14px; font-weight: 700; color: #f8fafc;")
        title_label.setWordWrap(True)
        header_texts.addWidget(title_label)

        header_row.addLayout(header_texts, stretch=1)
        layout.addLayout(header_row)

        story_label = QLabel(card.story)
        story_label.setStyleSheet("font-size: 14px; color: #dbe7f5;")
        story_label.setWordWrap(True)
        layout.addWidget(story_label)

        bullets_frame = QFrame()
        bullets_frame.setStyleSheet(
            "QFrame { background: #0b1220; border: 1px solid #1e293b; border-radius: 12px; }"
        )
        bullets_layout = QVBoxLayout(bullets_frame)
        bullets_layout.setContentsMargins(14, 10, 14, 10)
        bullets_layout.setSpacing(0)

        bullet_html = "<ul style='margin-top: 6px; margin-bottom: 6px;'>" + "".join(
            f"<li>{escape(point)}</li>" for point in card.bullet_points
        ) + "</ul>"
        bullets_label = QLabel(bullet_html)
        bullets_label.setTextFormat(Qt.TextFormat.RichText)
        bullets_label.setWordWrap(True)
        bullets_label.setStyleSheet("font-size: 13px; color: #d6deea;")
        bullets_layout.addWidget(bullets_label)
        layout.addWidget(bullets_frame)

        divider = QFrame()
        divider.setFixedHeight(1)
        divider.setStyleSheet(
            "QFrame { background: #243244; border: none; border-radius: 0px; }"
        )
        layout.addWidget(divider)

        note_label = QLabel(card.note)
        note_label.setStyleSheet("font-size: 12px; color: #94a3b8;")
        note_label.setWordWrap(True)
        layout.addWidget(note_label)

    def matches(self, query: str) -> bool:
        return not query or query in self.search_blob


class StartPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(22)

        title = QLabel("Quiz AWS AI Practitioner - AIF-C01 V2")
        title.setStyleSheet("font-size: 28px; font-weight: 900; color: #f8fafc;")
        title.setWordWrap(True)
        layout.addWidget(title)

        description = QLabel(
            "Simulado reproduz a prova (65 questoes, 90 min, resultado so no final). "
            "Treino foca nos dominios oficiais que voce escolher, com correcao a cada "
            "questao. Fixacao revisa o que cada servico faz."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px; color: #cbd5e1;")
        layout.addWidget(description)

        stats_grid = QGridLayout()
        stats_grid.setHorizontalSpacing(14)
        stats_grid.setVerticalSpacing(14)
        for column in range(3):
            stats_grid.setColumnStretch(column, 1)

        self.simulado_card = SummaryCard("Simulado")
        self.treino_card = SummaryCard("Treino por dominio")
        self.fixacao_card = SummaryCard("Fixacao")

        stats_grid.addWidget(self.simulado_card, 0, 0)
        stats_grid.addWidget(self.treino_card, 0, 1)
        stats_grid.addWidget(self.fixacao_card, 0, 2)
        layout.addLayout(stats_grid)

        buttons_grid = QGridLayout()
        buttons_grid.setHorizontalSpacing(14)
        buttons_grid.setVerticalSpacing(14)
        for column in range(3):
            buttons_grid.setColumnStretch(column, 1)

        self.simulado_button = QPushButton("Simulado")
        self.simulado_button.setMinimumHeight(74)
        self.simulado_button.setStyleSheet(PRIMARY_BUTTON_STYLE)

        self.treino_button = QPushButton("Treino")
        self.treino_button.setMinimumHeight(74)
        self.treino_button.setStyleSheet(TRAINING_BUTTON_STYLE)

        self.fixacao_button = QPushButton("Fixacao")
        self.fixacao_button.setMinimumHeight(74)
        self.fixacao_button.setStyleSheet(FIXATION_BUTTON_STYLE)

        buttons_grid.addWidget(self.simulado_button, 0, 0)
        buttons_grid.addWidget(self.treino_button, 0, 1)
        buttons_grid.addWidget(self.fixacao_button, 0, 2)
        layout.addLayout(buttons_grid)

        reference_title = QLabel("Consulta rapida")
        reference_title.setStyleSheet("font-size: 15px; font-weight: 800; color: #f8fafc;")
        layout.addWidget(reference_title)

        reference_grid = QGridLayout()
        reference_grid.setHorizontalSpacing(14)
        reference_grid.setVerticalSpacing(14)
        reference_grid.setColumnStretch(0, 1)
        reference_grid.setColumnStretch(1, 1)

        self.memory_card = SummaryCard("Card de memoria")
        self.service_list_card = SummaryCard("Lista de servicos")

        self.memory_button = QPushButton("Card de memoria")
        self.memory_button.setMinimumHeight(54)
        self.memory_button.setStyleSheet(MEMORY_BUTTON_STYLE)

        self.service_list_button = QPushButton("Lista de servicos")
        self.service_list_button.setMinimumHeight(54)
        self.service_list_button.setStyleSheet(SERVICE_LIST_BUTTON_STYLE)

        reference_grid.addWidget(self.memory_card, 0, 0)
        reference_grid.addWidget(self.service_list_card, 0, 1)
        reference_grid.addWidget(self.memory_button, 1, 0)
        reference_grid.addWidget(self.service_list_button, 1, 1)
        layout.addLayout(reference_grid)

        layout.addStretch(1)

        self.exit_button = QPushButton("Sair")
        self.exit_button.setMinimumHeight(46)
        self.exit_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        layout.addWidget(self.exit_button)


class TrainingSetupPage(QWidget):
    """Tela de escolha dos dominios oficiais e do tamanho do treino."""

    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)

        title = QLabel("Treino por dominio")
        title.setStyleSheet("font-size: 26px; font-weight: 900; color: #f8fafc;")
        layout.addWidget(title)

        description = QLabel(
            "Escolha um ou mais dominios oficiais da AIF-C01. Cada questao e corrigida "
            "na hora, com a explicacao. Use o seu aproveitamento por dominio (somando "
            "simulados e treinos) para atacar primeiro o ponto mais fraco."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px; color: #cbd5e1;")
        layout.addWidget(description)

        panel = QFrame()
        panel.setStyleSheet(PANEL_STYLE)
        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(18, 18, 18, 18)
        panel_layout.setSpacing(12)

        self.domain_checks: dict[int, QCheckBox] = {}
        for number in sorted(EXAM_DOMAINS):
            check = QCheckBox()
            check.setStyleSheet(
                "QCheckBox { font-size: 14px; color: #e2e8f0; border: none; "
                "background: transparent; padding: 4px; }"
                "QCheckBox::indicator { width: 18px; height: 18px; "
                "border: 2px solid #64748b; border-radius: 5px; background: #0f172a; }"
                "QCheckBox::indicator:checked { background: #7c3aed; border-color: #c4b5fd; }"
            )
            self.domain_checks[number] = check
            panel_layout.addWidget(check)
        layout.addWidget(panel)

        selection_row = QHBoxLayout()
        self.select_all_button = QPushButton("Marcar todos")
        self.select_all_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        self.clear_button = QPushButton("Limpar")
        self.clear_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        self.weakest_button = QPushButton("Marcar o mais fraco")
        self.weakest_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        for button in (self.select_all_button, self.clear_button, self.weakest_button):
            selection_row.addWidget(button)
        selection_row.addStretch(1)
        layout.addLayout(selection_row)

        size_row = QHBoxLayout()
        size_label = QLabel("Tamanho do treino:")
        size_label.setStyleSheet("font-size: 14px; color: #e2e8f0;")
        self.size_combo = QComboBox()
        self.size_combo.setStyleSheet(
            "QComboBox { background: #0f172a; color: #e5e7eb; border: 1px solid #334155; "
            "border-radius: 10px; padding: 8px 12px; min-width: 180px; }"
            "QComboBox QAbstractItemView { background: #0f172a; color: #e5e7eb; "
            "selection-background-color: #2563eb; }"
        )
        for label, value in TRAINING_SIZES:
            self.size_combo.addItem(label, value)
        self.size_combo.setCurrentIndex(1)
        self.available_label = QLabel()
        self.available_label.setStyleSheet("font-size: 13px; color: #94a3b8;")
        size_row.addWidget(size_label)
        size_row.addWidget(self.size_combo)
        size_row.addSpacing(12)
        size_row.addWidget(self.available_label)
        size_row.addStretch(1)
        layout.addLayout(size_row)

        layout.addStretch(1)

        controls = QHBoxLayout()
        self.start_button = QPushButton("Iniciar treino")
        self.start_button.setMinimumHeight(48)
        self.start_button.setStyleSheet(TRAINING_BUTTON_STYLE)
        self.menu_button = QPushButton("Voltar ao menu")
        self.menu_button.setMinimumHeight(48)
        self.menu_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        controls.addWidget(self.start_button)
        controls.addWidget(self.menu_button)
        layout.addLayout(controls)

        self.select_all_button.clicked.connect(lambda: self.set_all_checked(True))
        self.clear_button.clicked.connect(lambda: self.set_all_checked(False))

    def set_all_checked(self, checked: bool) -> None:
        for check in self.domain_checks.values():
            check.setChecked(checked)

    def selected_domains(self) -> list[int]:
        return [number for number, check in self.domain_checks.items() if check.isChecked()]

    def selected_size(self) -> int | None:
        return self.size_combo.currentData()


class MemoryCardsPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        title = QLabel("Cards de memoria")
        title.setStyleSheet("font-size: 26px; font-weight: 900; color: #f8fafc;")
        layout.addWidget(title)

        description = QLabel(
            "Pesquise um servico especifico ou role a lista completa. "
            "Os cards usam associacoes mnemotecnicas para ajudar a decorar o nome e a funcao."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px; color: #cbd5e1;")
        layout.addWidget(description)

        search_row = QHBoxLayout()
        search_row.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Pesquisar servico, nome ou funcao")
        self.search_input.addAction(
            create_search_icon(),
            QLineEdit.ActionPosition.LeadingPosition,
        )
        self.search_input.setMinimumHeight(44)
        search_row.addWidget(self.search_input, stretch=1)

        self.results_label = QLabel()
        self.results_label.setStyleSheet("font-size: 13px; color: #93c5fd;")
        search_row.addWidget(self.results_label)
        layout.addLayout(search_row)

        self.empty_state_label = QLabel("Nenhum servico encontrado para este filtro.")
        self.empty_state_label.setWordWrap(True)
        self.empty_state_label.setStyleSheet("font-size: 14px; color: #fca5a5;")
        self.empty_state_label.hide()
        layout.addWidget(self.empty_state_label)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.cards_container = QWidget()
        self.cards_layout = QVBoxLayout(self.cards_container)
        self.cards_layout.setContentsMargins(0, 0, 0, 0)
        self.cards_layout.setSpacing(14)
        self.scroll_area.setWidget(self.cards_container)

        layout.addWidget(self.scroll_area, stretch=1)

        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(14)

        self.start_button = QPushButton("Iniciar fixacao")
        self.start_button.setMinimumHeight(46)
        self.start_button.setStyleSheet(FIXATION_BUTTON_STYLE)

        self.menu_button = QPushButton("Voltar ao menu")
        self.menu_button.setMinimumHeight(46)
        self.menu_button.setStyleSheet(SECONDARY_BUTTON_STYLE)

        buttons_row.addWidget(self.start_button)
        buttons_row.addWidget(self.menu_button)
        layout.addLayout(buttons_row)

        self.card_widgets: list[MemoryCardWidget] = []

    def set_cards(self, cards: list[MemoryCard]) -> None:
        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        self.card_widgets = []
        for card in cards:
            widget = MemoryCardWidget(card)
            self.card_widgets.append(widget)
            self.cards_layout.addWidget(widget)
        self.cards_layout.addStretch(1)
        self.filter_cards("")

    def filter_cards(self, query: str) -> None:
        normalized_query = normalize_text(query.strip())
        visible_count = 0
        for widget in self.card_widgets:
            visible = widget.matches(normalized_query)
            widget.setVisible(visible)
            if visible:
                visible_count += 1

        self.results_label.setText(f"{visible_count} servicos visiveis")
        self.empty_state_label.setVisible(visible_count == 0)


class ServiceEntryWidget(QFrame):
    def __init__(self, entry: ServiceEntry) -> None:
        super().__init__()
        self.entry = entry
        self.search_blob = normalize_text(
            " ".join(
                [
                    entry.service,
                    entry.description,
                    entry.cue,
                    entry.category,
                    entry.difficulty,
                ]
            )
        )
        self.setStyleSheet(
            "QFrame { background: #0f172a; border: 1px solid #253247; border-radius: 18px; }"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 16)
        layout.setSpacing(12)

        header_row = QHBoxLayout()
        header_row.setSpacing(12)

        accent = QFrame()
        accent.setFixedWidth(5)
        accent.setStyleSheet(
            "QFrame { background: #38bdf8; border: none; border-radius: 3px; }"
        )
        header_row.addWidget(accent)

        service_label = QLabel(entry.service)
        service_label.setWordWrap(True)
        service_label.setStyleSheet("font-size: 20px; font-weight: 900; color: #e0f2fe;")
        header_row.addWidget(service_label, stretch=1)
        layout.addLayout(header_row)

        description_label = QLabel(entry.description)
        description_label.setWordWrap(True)
        description_label.setStyleSheet("font-size: 14px; color: #e2e8f0;")
        layout.addWidget(description_label)

        if normalize_text(entry.cue) != normalize_text(entry.description):
            cue_frame = QFrame()
            cue_frame.setStyleSheet(
                "QFrame { background: #111c2e; border: 1px solid #23324a; border-radius: 12px; }"
            )
            cue_layout = QVBoxLayout(cue_frame)
            cue_layout.setContentsMargins(14, 10, 14, 10)
            cue_layout.setSpacing(4)

            cue_title = QLabel("Quando lembrar dele")
            cue_title.setStyleSheet("font-size: 12px; font-weight: 800; color: #7dd3fc;")
            cue_layout.addWidget(cue_title)

            cue_label = QLabel(entry.cue)
            cue_label.setWordWrap(True)
            cue_label.setStyleSheet("font-size: 13px; color: #dbeafe;")
            cue_layout.addWidget(cue_label)
            layout.addWidget(cue_frame)

        meta_label = QLabel(
            f"Categoria: {entry.category}  |  Nivel: {entry.difficulty}"
        )
        meta_label.setWordWrap(True)
        meta_label.setStyleSheet("font-size: 12px; color: #94a3b8;")
        layout.addWidget(meta_label)

    def matches(self, query: str) -> bool:
        return not query or query in self.search_blob


class ServiceListPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        title = QLabel("Lista de servicos")
        title.setStyleSheet("font-size: 26px; font-weight: 900; color: #f8fafc;")
        layout.addWidget(title)

        description = QLabel(
            "Consulta rapida em ordem alfabetica para revisar a funcao de cada servico. "
            "Use a busca para localizar por nome, funcao ou dica de prova."
        )
        description.setWordWrap(True)
        description.setStyleSheet("font-size: 14px; color: #cbd5e1;")
        layout.addWidget(description)

        search_row = QHBoxLayout()
        search_row.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Pesquisar servico, funcao ou dica de prova")
        self.search_input.addAction(
            create_search_icon(),
            QLineEdit.ActionPosition.LeadingPosition,
        )
        self.search_input.setMinimumHeight(44)
        search_row.addWidget(self.search_input, stretch=1)

        self.results_label = QLabel()
        self.results_label.setStyleSheet("font-size: 13px; color: #93c5fd;")
        search_row.addWidget(self.results_label)
        layout.addLayout(search_row)

        self.empty_state_label = QLabel("Nenhum servico encontrado para este filtro.")
        self.empty_state_label.setWordWrap(True)
        self.empty_state_label.setStyleSheet("font-size: 14px; color: #fca5a5;")
        self.empty_state_label.hide()
        layout.addWidget(self.empty_state_label)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.entries_container = QWidget()
        self.entries_layout = QVBoxLayout(self.entries_container)
        self.entries_layout.setContentsMargins(0, 0, 0, 0)
        self.entries_layout.setSpacing(14)
        self.scroll_area.setWidget(self.entries_container)
        layout.addWidget(self.scroll_area, stretch=1)

        buttons_grid = QGridLayout()
        buttons_grid.setHorizontalSpacing(14)
        buttons_grid.setVerticalSpacing(14)
        buttons_grid.setColumnStretch(0, 1)
        buttons_grid.setColumnStretch(1, 1)

        self.memory_button = QPushButton("Abrir cards de memoria")
        self.memory_button.setMinimumHeight(46)
        self.memory_button.setStyleSheet(MEMORY_BUTTON_STYLE)

        self.menu_button = QPushButton("Voltar ao menu")
        self.menu_button.setMinimumHeight(46)
        self.menu_button.setStyleSheet(SECONDARY_BUTTON_STYLE)

        buttons_grid.addWidget(self.memory_button, 0, 0)
        buttons_grid.addWidget(self.menu_button, 0, 1)
        layout.addLayout(buttons_grid)

        self.entry_widgets: list[ServiceEntryWidget] = []

    def set_entries(self, entries: list[ServiceEntry]) -> None:
        while self.entries_layout.count():
            item = self.entries_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        self.entry_widgets = []
        for entry in entries:
            widget = ServiceEntryWidget(entry)
            self.entry_widgets.append(widget)
            self.entries_layout.addWidget(widget)
        self.entries_layout.addStretch(1)
        self.filter_entries("")

    def filter_entries(self, query: str) -> None:
        normalized_query = normalize_text(query.strip())
        visible_count = 0
        for widget in self.entry_widgets:
            visible = widget.matches(normalized_query)
            widget.setVisible(visible)
            if visible:
                visible_count += 1

        self.results_label.setText(f"{visible_count} servicos visiveis")
        self.empty_state_label.setVisible(visible_count == 0)


class QuizPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(24, 24, 24, 24)
        root_layout.setSpacing(14)

        self.mode_label = QLabel()
        self.mode_label.setStyleSheet(
            "font-size: 13px; font-weight: 800; color: #67e8f9; "
            "background: #0f172a; border: 1px solid #155e75; border-radius: 999px; "
            "padding: 8px 12px;"
        )
        root_layout.addWidget(self.mode_label, alignment=Qt.AlignmentFlag.AlignLeft)

        self.header_label = QLabel()
        self.header_label.setStyleSheet("font-size: 18px; font-weight: 800; color: #f8fafc;")
        root_layout.addWidget(self.header_label)

        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(18)
        self.score_label = QLabel()
        self.percent_label = QLabel()
        self.difficulty_label = QLabel()
        for widget in (self.score_label, self.percent_label, self.difficulty_label):
            widget.setStyleSheet("font-size: 13px; color: #cbd5e1;")
            stats_layout.addWidget(widget)
        stats_layout.addStretch(1)
        self.timer_label = QLabel()
        self.timer_label.setStyleSheet(
            "font-size: 15px; font-weight: 800; color: #fde68a; "
            "background: #1f1a0b; border: 1px solid #a16207; border-radius: 10px; "
            "padding: 6px 12px;"
        )
        self.timer_label.hide()
        stats_layout.addWidget(self.timer_label)
        root_layout.addLayout(stats_layout)

        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFormat("%v de %m respondidas")
        root_layout.addWidget(self.progress_bar)

        self.service_label = QLabel()
        self.service_label.setWordWrap(True)
        self.service_label.setStyleSheet(
            "font-size: 13px; font-weight: 700; color: #a7f3d0; background: #052e2b; "
            "border: 1px solid #115e59; border-radius: 10px; padding: 10px;"
        )
        self.service_label.hide()
        root_layout.addWidget(self.service_label)

        self.question_label = QLabel()
        self.question_label.setWordWrap(True)
        self.question_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.question_label.setStyleSheet("font-size: 17px; font-weight: 700; color: #f8fafc;")

        question_container = QWidget()
        question_layout = QVBoxLayout(question_container)
        question_layout.setContentsMargins(0, 0, 0, 0)
        question_layout.addWidget(self.question_label)
        question_layout.addStretch(1)

        question_scroll = QScrollArea()
        question_scroll.setWidgetResizable(True)
        question_scroll.setWidget(question_container)
        question_scroll.setMinimumHeight(130)
        question_scroll.setFrameShape(QFrame.Shape.NoFrame)
        root_layout.addWidget(question_scroll)

        self.option_group = QButtonGroup(self)
        self.option_cards: list[OptionCard] = []
        self.option_buttons: list[QRadioButton] = []
        for _ in range(4):
            card = OptionCard()
            self.option_group.addButton(card.radio)
            self.option_cards.append(card)
            self.option_buttons.append(card.radio)
            root_layout.addWidget(card)

        explanation_title = QLabel("Explicacao")
        explanation_title.setStyleSheet("font-size: 15px; font-weight: 800; color: #f8fafc;")
        root_layout.addWidget(explanation_title)

        self.explanation_browser = QTextBrowser()
        self.explanation_browser.setOpenExternalLinks(False)
        self.explanation_browser.setMinimumHeight(180)
        self.explanation_browser.hide()
        root_layout.addWidget(self.explanation_browser, stretch=1)

        controls = QHBoxLayout()
        self.confirm_button = QPushButton("Confirmar resposta")
        self.confirm_button.setEnabled(False)
        self.confirm_button.setStyleSheet(PRIMARY_BUTTON_STYLE)
        self.next_button = QPushButton("Proxima pergunta")
        self.next_button.hide()
        self.next_button.setStyleSheet(PRIMARY_BUTTON_STYLE)
        self.restart_button = QPushButton("Reiniciar")
        self.restart_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        self.menu_button = QPushButton("Voltar ao menu")
        self.menu_button.setStyleSheet(SECONDARY_BUTTON_STYLE)

        for button in (
            self.confirm_button,
            self.next_button,
            self.restart_button,
            self.menu_button,
        ):
            button.setMinimumHeight(42)
            controls.addWidget(button)
        root_layout.addLayout(controls)


class ResultsPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        title = QLabel("Resultado final")
        title.setStyleSheet("font-size: 24px; font-weight: 800; color: #f8fafc;")
        layout.addWidget(title)

        self.mode_label = QLabel()
        self.mode_label.setStyleSheet("font-size: 14px; font-weight: 700; color: #67e8f9;")
        layout.addWidget(self.mode_label)

        self.summary_label = QLabel()
        self.summary_label.setWordWrap(True)
        self.summary_label.setStyleSheet("font-size: 14px; color: #e2e8f0;")
        layout.addWidget(self.summary_label)

        self.best_label = QLabel()
        self.best_label.setWordWrap(True)
        self.best_label.setStyleSheet("font-size: 14px; color: #cbd5e1;")
        layout.addWidget(self.best_label)

        self.domain_title = QLabel("Acertos por dominio oficial")
        self.domain_title.setStyleSheet("font-size: 16px; font-weight: 800; color: #f8fafc;")
        layout.addWidget(self.domain_title)

        self.domain_browser = QTextBrowser()
        self.domain_browser.setMinimumHeight(170)
        self.domain_browser.setMaximumHeight(220)
        layout.addWidget(self.domain_browser)

        errors_title = QLabel("Perguntas erradas")
        errors_title.setStyleSheet("font-size: 16px; font-weight: 800; color: #f8fafc;")
        layout.addWidget(errors_title)

        self.errors_browser = QTextBrowser()
        self.errors_browser.setMinimumHeight(260)
        layout.addWidget(self.errors_browser, stretch=1)

        controls = QHBoxLayout()
        self.restart_button = QPushButton("Iniciar novamente")
        self.restart_button.setStyleSheet(PRIMARY_BUTTON_STYLE)
        self.review_button = QPushButton("Revisar questoes erradas")
        self.review_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        self.menu_button = QPushButton("Voltar ao menu")
        self.menu_button.setStyleSheet(SECONDARY_BUTTON_STYLE)
        self.exit_button = QPushButton("Sair")
        self.exit_button.setStyleSheet(SECONDARY_BUTTON_STYLE)

        for button in (
            self.restart_button,
            self.review_button,
            self.menu_button,
            self.exit_button,
        ):
            button.setMinimumHeight(42)
            controls.addWidget(button)
        layout.addLayout(controls)


class MainWindow(QMainWindow):
    def __init__(
        self,
        *,
        simulado_questions: list[Question],
        fixation_questions: list[Question],
        memory_cards: list[MemoryCard],
        service_entries: list[ServiceEntry],
        store: ProgressStore,
    ) -> None:
        super().__init__()
        # O Treino usa o mesmo banco do Simulado, filtrado por dominio.
        self.question_sets = {
            "simulado": simulado_questions,
            "treino": simulado_questions,
            "fixacao": fixation_questions,
        }
        self.training_domains: list[int] = []
        self.training_size: int | None = None
        self.questions_by_mode = {
            mode_name: {question.id: question for question in questions}
            for mode_name, questions in self.question_sets.items()
        }
        self.memory_cards = sorted(memory_cards, key=lambda card: service_sort_key(card.service))
        self.service_entries = sorted(
            service_entries,
            key=lambda entry: service_sort_key(entry.service),
        )
        self.store = store
        self.session: QuizSession | None = None
        self.last_recorded_signature: tuple[str, bool, int, int] | None = None
        self.remaining_seconds = 0
        self.exam_timer = QTimer(self)
        self.exam_timer.setInterval(1000)
        self.exam_timer.timeout.connect(self._tick_exam_timer)

        self.setWindowTitle("Quiz AWS AI Practitioner - AIF-C01 V2")
        self.resize(1140, 860)
        self.setMinimumSize(760, 620)
        self._apply_theme()

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.start_page = StartPage()
        self.training_page = TrainingSetupPage()
        self.memory_cards_page = MemoryCardsPage()
        self.service_list_page = ServiceListPage()
        self.quiz_page = QuizPage()
        self.results_page = ResultsPage()

        self.stack.addWidget(self.start_page)
        self.stack.addWidget(self.training_page)
        self.stack.addWidget(self.memory_cards_page)
        self.stack.addWidget(self.service_list_page)
        self.stack.addWidget(self.quiz_page)
        self.stack.addWidget(self.results_page)

        self.start_page.simulado_button.clicked.connect(self.start_simulado)
        self.start_page.treino_button.clicked.connect(self.show_training_setup)
        self.start_page.fixacao_button.clicked.connect(self.start_fixacao)
        self.start_page.memory_button.clicked.connect(self.show_memory_cards)
        self.start_page.service_list_button.clicked.connect(self.show_service_list)
        self.start_page.exit_button.clicked.connect(self.close)

        for check in self.training_page.domain_checks.values():
            check.toggled.connect(self._update_training_state)
        self.training_page.size_combo.currentIndexChanged.connect(self._update_training_state)
        self.training_page.weakest_button.clicked.connect(self.select_weakest_domain)
        self.training_page.start_button.clicked.connect(self.start_treino)
        self.training_page.menu_button.clicked.connect(self.return_to_menu)

        self.memory_cards_page.search_input.textChanged.connect(
            self.memory_cards_page.filter_cards
        )
        self.memory_cards_page.start_button.clicked.connect(self.start_fixacao)
        self.memory_cards_page.menu_button.clicked.connect(self.return_to_menu)

        self.service_list_page.search_input.textChanged.connect(
            self.service_list_page.filter_entries
        )
        self.service_list_page.memory_button.clicked.connect(self.show_memory_cards)
        self.service_list_page.menu_button.clicked.connect(self.return_to_menu)

        self.quiz_page.option_group.buttonClicked.connect(self._update_confirm_state)
        for card in self.quiz_page.option_cards:
            card.clicked.connect(self._update_confirm_state)
        self.quiz_page.confirm_button.clicked.connect(self.confirm_answer)
        self.quiz_page.next_button.clicked.connect(self.go_to_next_question)
        self.quiz_page.restart_button.clicked.connect(self.restart_current_mode)
        self.quiz_page.menu_button.clicked.connect(self.return_to_menu)

        self.results_page.restart_button.clicked.connect(self.restart_mode_from_results)
        self.results_page.review_button.clicked.connect(self.start_review_session)
        self.results_page.menu_button.clicked.connect(self.return_to_menu)
        self.results_page.exit_button.clicked.connect(self.close)

        self.memory_cards_page.set_cards(self.memory_cards)
        self.service_list_page.set_entries(self.service_entries)
        self.refresh_start_page()
        self.stack.setCurrentWidget(self.start_page)

    def _apply_theme(self) -> None:
        self.setStyleSheet(
            """
            QMainWindow, QStackedWidget, QWidget {
                background-color: #0b1220;
                color: #e5e7eb;
            }
            QLabel {
                background: transparent;
            }
            QScrollArea {
                background: transparent;
                border: none;
            }
            QTextBrowser {
                background: #0f172a;
                color: #e5e7eb;
                border: 1px solid #23324a;
                border-radius: 12px;
                padding: 8px;
            }
            QLineEdit {
                background: #0f172a;
                color: #e5e7eb;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 10px 12px;
                selection-background-color: #2563eb;
            }
            QProgressBar {
                background: #0f172a;
                color: #e5e7eb;
                border: 1px solid #334155;
                border-radius: 10px;
                text-align: center;
                min-height: 18px;
            }
            QProgressBar::chunk {
                background: #2563eb;
                border-radius: 10px;
            }
            """
        )

    def refresh_start_page(self) -> None:
        simulado_stats = self.store.mode_summary("simulado")
        fixacao_stats = self.store.mode_summary("fixacao")
        treino_stats = self.store.mode_summary("treino")

        exam_total = min(EXAM_QUESTION_COUNT, len(self.question_sets["simulado"]))
        self.start_page.simulado_card.set_body(
            f"Formato da prova: {exam_total} questoes em {EXAM_DURATION_SECONDS // 60} min\n"
            f"Banco: {len(self.question_sets['simulado'])} perguntas\n"
            f"Melhor: {self._format_score(simulado_stats['best_score'])}\n"
            f"Tentativas: {simulado_stats['total_quizzes']}"
        )
        weakest = self._weakest_domain()
        weakest_text = (
            f"Ponto mais fraco: dominio {weakest}"
            if weakest is not None
            else "Escolha os dominios que quer reforcar"
        )
        self.start_page.treino_card.set_body(
            "Correcao e explicacao a cada questao\n"
            f"{weakest_text}\n"
            f"Melhor: {self._format_score(treino_stats['best_score'])}\n"
            f"Tentativas: {treino_stats['total_quizzes']}"
        )
        self.start_page.fixacao_card.set_body(
            f"{len(self.question_sets['fixacao'])} perguntas\n"
            f"Melhor: {self._format_score(fixacao_stats['best_score'])}\n"
            f"Tentativas: {fixacao_stats['total_quizzes']}"
        )
        self.start_page.memory_card.set_body(
            f"{len(self.memory_cards)} cards disponiveis\n"
            "Pesquise por nome, funcao ou associacao de memoria"
        )
        self.start_page.service_list_card.set_body(
            f"{len(self.service_entries)} servicos em ordem alfabetica\n"
            "Busca por nome, funcao e dica de prova"
        )

    def show_memory_cards(self) -> None:
        self.memory_cards_page.search_input.clear()
        self.memory_cards_page.filter_cards("")
        self.stack.setCurrentWidget(self.memory_cards_page)

    def show_service_list(self) -> None:
        self.service_list_page.search_input.clear()
        self.service_list_page.filter_entries("")
        self.stack.setCurrentWidget(self.service_list_page)

    def start_simulado(self) -> None:
        self._start_session(mode_name="simulado", review_only=False)

    def start_fixacao(self) -> None:
        self._start_session(mode_name="fixacao", review_only=False)

    def domain_stats(self) -> dict[int, tuple[int, int]]:
        """Acertos e total acumulados por dominio (simulados e treinos)."""
        raw = self.store.summary().get("domain_performance", {})
        stats: dict[int, tuple[int, int]] = {}
        for key, entry in raw.items():
            try:
                number = int(key)
            except (TypeError, ValueError):
                continue
            if number in EXAM_DOMAINS and isinstance(entry, dict):
                stats[number] = (int(entry.get("correct", 0)), int(entry.get("total", 0)))
        return stats

    def _weakest_domain(self) -> int | None:
        stats = {number: value for number, value in self.domain_stats().items() if value[1]}
        if not stats:
            return None
        return min(stats, key=lambda number: (stats[number][0] / stats[number][1], number))

    def show_training_setup(self) -> None:
        bank = self.question_sets["treino"]
        stats = self.domain_stats()
        for number, check in self.training_page.domain_checks.items():
            domain = EXAM_DOMAINS[number]
            available = sum(1 for question in bank if question.domain == number)
            correct, total = stats.get(number, (0, 0))
            performance = (
                f"seu aproveitamento: {correct / total * 100:.0f}% ({correct}/{total})"
                if total
                else "ainda sem historico"
            )
            check.setText(
                f"Dominio {number}: {domain.name} (peso {domain.weight}% na prova)\n"
                f"{available} questoes no banco | {performance}"
            )
        if self.training_domains:
            for number, check in self.training_page.domain_checks.items():
                check.setChecked(number in self.training_domains)
        self._update_training_state()
        self.stack.setCurrentWidget(self.training_page)

    def select_weakest_domain(self) -> None:
        weakest = self._weakest_domain()
        if weakest is None:
            QMessageBox.information(
                self,
                "Sem historico",
                "Ainda nao ha respostas registradas. Faca um simulado ou escolha os "
                "dominios manualmente.",
            )
            return
        for number, check in self.training_page.domain_checks.items():
            check.setChecked(number == weakest)

    def _update_training_state(self) -> None:
        domains = self.training_page.selected_domains()
        bank = self.question_sets["treino"]
        available = sum(1 for question in bank if question.domain in domains)
        size = self.training_page.selected_size()
        if not domains:
            self.training_page.available_label.setText("Selecione pelo menos um dominio.")
        else:
            planned = available if size is None else min(size, available)
            self.training_page.available_label.setText(
                f"{available} questoes disponiveis | este treino tera {planned}"
            )
        self.training_page.start_button.setEnabled(bool(domains) and available > 0)

    def start_treino(self) -> None:
        domains = self.training_page.selected_domains()
        if not domains:
            QMessageBox.warning(
                self,
                "Escolha um dominio",
                "Marque pelo menos um dominio para treinar.",
            )
            return
        self.training_domains = domains
        self.training_size = self.training_page.selected_size()
        self._start_session(mode_name="treino", review_only=False)

    def start_review_session(self) -> None:
        if not self.session:
            return

        wrong_ids = self.session.incorrect_question_ids()
        if not wrong_ids:
            QMessageBox.information(
                self,
                "Nada para revisar",
                "Voce nao errou nenhuma pergunta na ultima rodada.",
            )
            return

        question_map = self.questions_by_mode[self.session.mode_name]
        selected_questions = [question_map[item_id] for item_id in wrong_ids]
        self._start_session(
            mode_name=self.session.mode_name,
            review_only=True,
            selected_questions=selected_questions,
        )

    def _start_session(
        self,
        *,
        mode_name: str,
        review_only: bool,
        selected_questions: list[Question] | None = None,
    ) -> None:
        exam_mode = mode_name == "simulado" and not review_only
        questions = selected_questions or self.question_sets[mode_name]
        mode_label = MODE_LABELS[mode_name]
        if exam_mode:
            questions = select_exam_questions(questions)
        elif mode_name == "treino" and not selected_questions:
            questions = select_training_questions(
                questions, self.training_domains, count=self.training_size
            )
        if mode_name == "treino" and self.training_domains:
            mode_label = "Treino - dominio " + ", ".join(
                str(number) for number in sorted(self.training_domains)
            )
        self.session = QuizSession(
            questions,
            review_only=review_only,
            mode_name=mode_name,
            mode_label=mode_label,
            exam_mode=exam_mode,
        )
        self.last_recorded_signature = None
        self.exam_timer.stop()
        if exam_mode:
            self.remaining_seconds = EXAM_DURATION_SECONDS
            self._update_timer_label()
            self.quiz_page.timer_label.show()
            self.exam_timer.start()
        else:
            self.quiz_page.timer_label.hide()
        self.render_current_question()
        self.stack.setCurrentWidget(self.quiz_page)

    def render_current_question(self) -> None:
        if not self.session:
            return

        current = self.session.current
        self.quiz_page.mode_label.setText(f"Modo: {self.session.attempt_label}")
        self.quiz_page.header_label.setText(
            f"Pergunta {self.session.index + 1} de {self.session.total_questions}"
        )
        if self.session.exam_mode:
            # Na prova real nao ha placar parcial: o resultado aparece so no final.
            self.quiz_page.score_label.setText(
                f"Respondidas: {self.session.answered_count}"
            )
            self.quiz_page.percent_label.setText("Resultado so ao final")
        else:
            self.quiz_page.score_label.setText(
                f"Acertos: {self.session.correct_count} | Erros: {self.session.error_count}"
            )
            self.quiz_page.percent_label.setText(
                f"Aproveitamento: {self.session.accuracy_percentage:.2f}%"
            )
        self.quiz_page.difficulty_label.setText(
            f"Nivel da questao: {current.question.difficulty}"
        )
        self.quiz_page.progress_bar.setRange(0, self.session.total_questions)
        self.quiz_page.progress_bar.setValue(self.session.answered_count)
        self.quiz_page.question_label.setText(current.question.question)
        self.quiz_page.service_label.hide()
        self.quiz_page.explanation_browser.hide()
        self.quiz_page.explanation_browser.clear()
        self.quiz_page.next_button.hide()
        self.quiz_page.confirm_button.show()
        self.quiz_page.confirm_button.setEnabled(False)
        if self.session.exam_mode:
            self.quiz_page.confirm_button.setText(
                "Confirmar e finalizar"
                if self.session.is_last_question
                else "Confirmar e avancar"
            )
        else:
            self.quiz_page.confirm_button.setText("Confirmar resposta")

        for card in self.quiz_page.option_cards:
            self.quiz_page.option_group.setExclusive(False)
            card.set_checked(False)
            self.quiz_page.option_group.setExclusive(True)
            card.set_enabled(True)
            card.apply_state_style(OPTION_BASE_STYLE)

        for index, option in enumerate(current.options):
            self.quiz_page.option_cards[index].set_text(
                f"{OPTION_LETTERS[index]}) {option.text}"
            )

    def _update_confirm_state(self) -> None:
        self.quiz_page.confirm_button.setEnabled(self.selected_option_index() is not None)

    def selected_option_index(self) -> int | None:
        for index, button in enumerate(self.quiz_page.option_buttons):
            if button.isChecked():
                return index
        return None

    def confirm_answer(self) -> None:
        if not self.session:
            return

        selected_index = self.selected_option_index()
        if selected_index is None:
            QMessageBox.warning(
                self,
                "Selecione uma alternativa",
                "Escolha uma resposta antes de confirmar.",
            )
            return

        record = self.session.answer_current(selected_index)
        if self.session.exam_mode:
            self.go_to_next_question()
            return

        self.quiz_page.score_label.setText(
            f"Acertos: {self.session.correct_count} | Erros: {self.session.error_count}"
        )
        self.quiz_page.percent_label.setText(
            f"Aproveitamento: {self.session.accuracy_percentage:.2f}%"
        )
        self.quiz_page.progress_bar.setValue(self.session.answered_count)

        current_options = self.session.current.options
        for index, option in enumerate(current_options):
            card = self.quiz_page.option_cards[index]
            card.set_enabled(False)
            if option.correct:
                card.apply_state_style(OPTION_CORRECT_STYLE)
            elif index == selected_index and not option.correct:
                card.apply_state_style(OPTION_WRONG_STYLE)
            else:
                card.apply_state_style(OPTION_BASE_STYLE)

        feedback = "Resposta correta." if record.is_correct else "Resposta incorreta."
        self.quiz_page.explanation_browser.setHtml(
            self._build_explanation_html(feedback, record)
        )
        self.quiz_page.explanation_browser.show()
        self.quiz_page.service_label.setText(
            f"Servico relacionado: {self.session.current.question.service}"
        )
        self.quiz_page.service_label.show()
        self.quiz_page.confirm_button.hide()
        self.quiz_page.next_button.setText(
            "Finalizar quiz" if self.session.is_last_question else "Proxima pergunta"
        )
        self.quiz_page.next_button.show()

    def _build_explanation_html(self, feedback: str, record) -> str:
        return (
            f"<h3>{escape(feedback)}</h3>"
            f"<p><b>Dominio:</b> {escape(domain_label(record.domain))}<br>"
            f"<b>Categoria:</b> {escape(record.category)}<br>"
            f"<b>Resposta escolhida:</b> {escape(record.selected_text)}<br>"
            f"<b>Resposta correta:</b> {escape(record.correct_text)}</p>"
            f"<p>{escape(record.explanation)}</p>"
        )

    def go_to_next_question(self) -> None:
        if not self.session:
            return
        if self.session.is_last_question:
            self.finish_session()
            return

        self.session.next_question()
        self.render_current_question()

    def _update_timer_label(self) -> None:
        minutes, seconds = divmod(max(0, self.remaining_seconds), 60)
        self.quiz_page.timer_label.setText(f"Tempo restante: {minutes:02d}:{seconds:02d}")

    def _tick_exam_timer(self) -> None:
        if not self.session or not self.session.exam_mode:
            self.exam_timer.stop()
            return
        self.remaining_seconds -= 1
        self._update_timer_label()
        if self.remaining_seconds <= 0:
            self.handle_exam_timeout()

    def handle_exam_timeout(self, *, notify: bool = True) -> None:
        if not self.session:
            return
        self.exam_timer.stop()
        self.session.timed_out = True
        self.session.finish_unanswered()
        self.finish_session()
        if notify:
            QMessageBox.information(
                self,
                "Tempo esgotado",
                "Os 90 minutos terminaram. As questoes sem resposta foram contadas como erradas.",
            )

    def finish_session(self) -> None:
        if not self.session:
            return
        self.exam_timer.stop()

        signature = (
            self.session.mode_name,
            self.session.review_only,
            self.session.correct_count,
            self.session.total_questions,
        )
        if self.last_recorded_signature != signature:
            self.store.record_attempt(self.session)
            self.last_recorded_signature = signature

        self.refresh_start_page()
        self.render_results()
        self.stack.setCurrentWidget(self.results_page)

    def render_results(self) -> None:
        if not self.session:
            return

        percent = (self.session.correct_count / self.session.total_questions) * 100
        errors = [item for item in self.session.answered_records if not item.is_correct]
        mode_best = self.store.mode_summary(self.session.mode_name)["best_score"]

        self.results_page.mode_label.setText(f"Modo concluido: {self.session.attempt_label}")
        summary_parts = [
            f"Total de questoes: {self.session.total_questions}",
            f"Acertos: {self.session.correct_count}",
            f"Erros: {self.session.error_count}",
            f"Nota geral: {percent:.2f}%",
        ]
        if self.session.exam_mode:
            unanswered = sum(
                1
                for item in self.session.answered_records
                if item.selected_text == UNANSWERED_TEXT
            )
            if unanswered:
                summary_parts.append(f"Sem resposta: {unanswered}")
            verdict = "Aprovado" if percent >= EXAM_PASS_PERCENT else "Reprovado"
            summary_parts.append(
                f"{verdict} (referencia de {EXAM_PASS_PERCENT:.0f}% de acertos)"
            )
            if self.session.timed_out:
                summary_parts.append("Tempo esgotado")
        else:
            summary_parts.append(f"Classificacao: {self._classification(percent)}")
        self.results_page.summary_label.setText(" | ".join(summary_parts))

        breakdown = [item for item in self.session.domain_breakdown() if item[0]]
        show_domains = bool(breakdown)
        self.results_page.domain_title.setVisible(show_domains)
        self.results_page.domain_browser.setVisible(show_domains)
        if show_domains:
            self.results_page.domain_browser.setHtml(self._build_domain_html(breakdown))
        self.results_page.best_label.setText(
            f"Melhor resultado neste modo: {self._format_score(mode_best)}"
        )

        if not errors:
            self.results_page.errors_browser.setHtml(
                "<p><b>Parabens:</b> nenhuma pergunta foi respondida incorretamente.</p>"
            )
        else:
            blocks: list[str] = []
            for index, item in enumerate(errors, start=1):
                blocks.append(
                    f"<h3>Erro {index}</h3>"
                    f"<p><b>Pergunta:</b> {escape(item.prompt)}</p>"
                    f"<p><b>Resposta escolhida:</b> {escape(item.selected_text)}<br>"
                    f"<b>Resposta correta:</b> {escape(item.correct_text)}<br>"
                    f"<b>Servico:</b> {escape(item.service)}<br>"
                    f"<b>Dificuldade:</b> {escape(item.difficulty)}<br>"
                    f"<b>Dominio:</b> {escape(domain_label(item.domain))}<br>"
                    f"<b>Categoria:</b> {escape(item.category)}</p>"
                    f"<p>{escape(item.explanation)}</p>"
                )
            self.results_page.errors_browser.setHtml("".join(blocks))

        self.results_page.review_button.setEnabled(bool(errors))

    def _build_domain_html(self, breakdown: list[tuple[int, int, int]]) -> str:
        rows: list[str] = []
        for number, correct, total in breakdown:
            domain = EXAM_DOMAINS[number]
            domain_percent = (correct / total) * 100 if total else 0.0
            color = "#4ade80" if domain_percent >= EXAM_PASS_PERCENT else "#f87171"
            rows.append(
                "<tr>"
                f"<td>{domain.number}. {escape(domain.name)}</td>"
                f"<td align='center'>{domain.weight}%</td>"
                f"<td align='center'>{correct}/{total}</td>"
                f"<td align='center' style='color:{color}; font-weight:700'>"
                f"{domain_percent:.0f}%</td>"
                "</tr>"
            )
        return (
            "<table width='100%' cellspacing='0' cellpadding='4'>"
            "<tr><th align='left'>Dominio</th><th>Peso na prova</th>"
            "<th>Acertos</th><th>Aproveitamento</th></tr>"
            f"{''.join(rows)}</table>"
        )

    def restart_current_mode(self) -> None:
        if not self.session:
            return

        action = "revisao de erros" if self.session.review_only else self.session.mode_label
        reply = QMessageBox.question(
            self,
            "Reiniciar tentativa",
            f"Deseja reiniciar {action}? O progresso desta tentativa sera perdido.",
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        if self.session.review_only:
            selected_questions = [item.question for item in self.session.questions]
            self._start_session(
                mode_name=self.session.mode_name,
                review_only=True,
                selected_questions=selected_questions,
            )
        else:
            self._start_session(mode_name=self.session.mode_name, review_only=False)

    def restart_mode_from_results(self) -> None:
        if not self.session:
            return
        self._start_session(mode_name=self.session.mode_name, review_only=False)

    def return_to_menu(self) -> None:
        if self.stack.currentWidget() is self.quiz_page and self.session:
            reply = QMessageBox.question(
                self,
                "Voltar ao menu",
                "Deseja voltar ao menu inicial? A tentativa em andamento sera descartada.",
            )
            if reply != QMessageBox.StandardButton.Yes:
                return

        self.exam_timer.stop()
        self.refresh_start_page()
        self.stack.setCurrentWidget(self.start_page)

    def _format_score(self, score: dict[str, object]) -> str:
        total = int(score.get("total", 0) or 0)
        if not total:
            return "ainda nao registrado"
        correct = int(score.get("correct", 0) or 0)
        percent = float(score.get("percent", 0.0) or 0.0)
        return f"{correct}/{total} ({percent:.2f}%)"

    def _classification(self, percent: float) -> str:
        if percent >= 90:
            return "Excelente"
        if percent >= 75:
            return "Muito bom"
        if percent >= 60:
            return "Bom"
        if percent >= 40:
            return "Em desenvolvimento"
        return "Reforco necessario"
