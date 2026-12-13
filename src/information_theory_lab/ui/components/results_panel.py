from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView
)

from src.information_theory_lab.ui.components.metric_card import MetricCard


class ResultsPanel(QWidget):

    def __init__(self):
        super().__init__()

        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)

        title = QLabel("Analysis results")
        title.setObjectName("panel_title")

        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(15)

        self.entropy_card = MetricCard(
            "Shannon Entropy",
            "bits / character"
        )

        self.alphabet_card = MetricCard(
            "Alphabet Size",
            "unique characters"
        )

        metrics_layout.addWidget(self.entropy_card)
        metrics_layout.addWidget(self.alphabet_card)

        distribution_title = QLabel("Character distribution")
        distribution_title.setObjectName("panel_title")

        self.frequency_table = QTableWidget(0, 3)
        self.frequency_table.setHorizontalHeaderLabels(
            ["Character", "Count", "Relative Frequency"]
        )

        self.frequency_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.frequency_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.frequency_table.setMaximumHeight(220)

        layout.addWidget(title)
        layout.addLayout(metrics_layout)
        layout.addWidget(distribution_title)
        layout.addWidget(self.frequency_table)

    def display_results(self, result):
        self.entropy_card.set_value(
            f"{result.entropy:.4f}"
        )

        self.alphabet_card.set_value(
            str(result.alphabet_size)
        )

        self.frequency_table.setRowCount(
            len(result.frequencies)
        )

        for row, frequency in enumerate(result.frequencies):
            self.frequency_table.setItem(
                row,
                0,
                QTableWidgetItem(repr(frequency.character))
            )

            self.frequency_table.setItem(
                row,
                1,
                QTableWidgetItem(str(frequency.count))
            )

            self.frequency_table.setItem(
                row,
                2,
                QTableWidgetItem(
                    f"{frequency.relative_frequency:.4f}"
                )
            )
