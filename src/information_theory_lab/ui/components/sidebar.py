from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel,
    QPushButton
)


class Sidebar(QFrame):

    def __init__(self):
        super().__init__()

        self._setup_ui()

    def _setup_ui(self):
        self.setObjectName("sidebar")
        self.setFixedWidth(220)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 25, 20, 20)
        layout.setSpacing(15)

        title = QLabel("Information\nTheory Lab")
        title.setObjectName("app_title")

        workspace_label = QLabel("WORKSPACE")
        workspace_label.setObjectName("section_label")

        self.text_analyzer_button = QPushButton("Text Analyzer")
        self.text_analyzer_button.setObjectName("nav_button")
        self.text_analyzer_button.setEnabled(False)

        layout.addWidget(title)
        layout.addSpacing(25)
        layout.addWidget(workspace_label)
        layout.addWidget(self.text_analyzer_button)
        layout.addStretch()

        version = QLabel("Version 0.1.0")
        version.setObjectName("version_label")

        layout.addWidget(version)
