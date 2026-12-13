
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit
)


class InputPanel(QFrame):

    analysis_requested = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("panel")

        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Input text")
        title.setObjectName("panel_title")

        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText(
            "Enter your text here..."
        )
        self.text_input.setMinimumHeight(130)

        self.character_count = QLabel("0 characters")
        self.character_count.setObjectName("subtitle")

        self.text_input.textChanged.connect(
            self._update_character_count
        )

        self.analyze_button = QPushButton("Analyze")
        self.analyze_button.setObjectName("primary_button")

        self.analyze_button.clicked.connect(
            self._on_analyze_clicked
        )

        layout.addWidget(title)
        layout.addWidget(self.text_input)
        layout.addWidget(self.character_count)
        layout.addWidget(
            self.analyze_button,
            alignment=Qt.AlignmentFlag.AlignRight
        )

    def _update_character_count(self):
        text = self.text_input.toPlainText()

        self.character_count.setText(
            f"{len(text)} characters"
        )

    def _on_analyze_clicked(self):
        text = self.text_input.toPlainText()

        if not text:
            self.character_count.setText(
                "Please enter some text."
            )
            return

        self.analysis_requested.emit(text)
