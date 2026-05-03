import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication

from src.views.main_window import MainWindow

BASE_DIR = Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Load external QSS
    qss_path = BASE_DIR / "styles" / "style.qss"
    if qss_path.exists():
        with open(qss_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())

    window = MainWindow()
    window.show()
    sys.exit(app.exec())
