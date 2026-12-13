from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout
)

from src.information_theory_lab.ui.components.sidebar import Sidebar
from src.information_theory_lab.ui.pages.text_analyzer_page import TextAnalyzerPage
from src.information_theory_lab.ui.styles.theme import apply_theme


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Information Theory Lab")
        self.resize(1100, 750)
        self.setMinimumSize(850, 600)

        self._setup_ui()
        apply_theme(self)

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        sidebar = Sidebar()
        self.text_analyzer_page = TextAnalyzerPage()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.text_analyzer_page, 1)

    def connect_analysis(self, handler):
        self.text_analyzer_page.analysis_requested.connect(handler)

    def display_results(self, result):
        self.text_analyzer_page.display_results(result)
