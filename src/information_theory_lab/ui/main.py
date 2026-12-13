import sys

from PySide6.QtWidgets import QApplication

from src.information_theory_lab.ui.main_window import MainWindow
from src.information_theory_lab.application.text_analyzer import analyze_text


def main():
    app = QApplication(sys.argv)

    window = MainWindow()

    def handle_analysis(text):
        result = analyze_text(text)
        window.display_results(result)

    window.connect_analysis(handle_analysis)

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()