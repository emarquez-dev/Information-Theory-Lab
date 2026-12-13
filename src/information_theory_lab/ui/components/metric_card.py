from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)


class MetricCard(QFrame):

    def __init__(self, title: str, description: str):
        super().__init__()

        self.setObjectName("metric_card")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 15, 18, 15)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("metric_title")

        self.value_label = QLabel("—")
        self.value_label.setObjectName("metric_value")

        self.description_label = QLabel(description)
        self.description_label.setObjectName("subtitle")

        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)
        layout.addWidget(self.description_label)

    def set_value(self, value: str):
        self.value_label.setText(value)
