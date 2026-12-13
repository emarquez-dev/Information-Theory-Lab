
def apply_theme(window):
    window.setStyleSheet("""
        QMainWindow {
            background-color: #20232E;
        }

        QWidget {
            color: #E5E7EB;
            font-family: "Segoe UI";
            font-size: 10pt;
        }

        #sidebar {
            background-color: #191C25;
        }

        #app_title {
            font-size: 17pt;
            font-weight: bold;
            color: #A5B4FC;
        }

        #section_label, #version_label {
            color: #9299AA;
            font-size: 8pt;
        }

        #nav_button {
            background-color: #30364A;
            color: #FFFFFF;
            text-align: left;
            padding: 12px;
            border: none;
            border-radius: 6px;
        }

        #page_title {
            font-size: 21pt;
            font-weight: bold;
        }

        #subtitle {
            color: #9299AA;
            font-size: 9pt;
        }

        #panel, #metric_card {
            background-color: #292D3A;
            border: 1px solid #383D4D;
            border-radius: 8px;
        }

        #panel_title {
            font-size: 12pt;
            font-weight: bold;
        }

        QTextEdit {
            background-color: #1D202A;
            border: 1px solid #41475A;
            border-radius: 5px;
            padding: 10px;
            selection-background-color: #6474C9;
        }

        #primary_button {
            background-color: #6474C9;
            border: none;
            border-radius: 5px;
            padding: 10px 25px;
            font-weight: bold;
        }

        #primary_button:hover {
            background-color: #7889DE;
        }

        #metric_title {
            color: #9299AA;
            font-size: 9pt;
        }

        #metric_value {
            font-size: 23pt;
            font-weight: bold;
        }

        QTableWidget {
            background-color: #292D3A;
            border: 1px solid #383D4D;
            gridline-color: #383D4D;
            border-radius: 5px;
        }

        QHeaderView::section {
            background-color: #353A49;
            padding: 8px;
            border: none;
            font-weight: bold;
        }
    """)
