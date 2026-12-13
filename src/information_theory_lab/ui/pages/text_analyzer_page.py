from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)

from src.information_theory_lab.ui.components.input_panel import InputPanel
from src.information_theory_lab.ui.components.results_panel import ResultsPanel


class TextAnalyzerPage(QWidget):

    analysis_requested = Signal(str)

    def __init__(self):
        super().__init__()

        self._setup_ui()
        self._connect_signals()

    def _setup_ui(self):
        layout = QVBoxLayout(self)

        layout.setContentsMargins(35, 30, 35, 30)
        layout.setSpacing(20)

        title = QLabel("Text Analyzer")
        title.setObjectName("page_title")

        subtitle = QLabel(
            "Analyze the information content of your text."
        )
        subtitle.setObjectName("subtitle")

        self.input_panel = InputPanel()
        self.results_panel = ResultsPanel()

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.input_panel)
        layout.addWidget(self.results_panel)
        layout.addStretch()

    def _connect_signals(self):
        self.input_panel.analysis_requested.connect(
            self.analysis_requested.emit
        )

    def display_results(self, result):
        self.results_panel.display_results(result)
