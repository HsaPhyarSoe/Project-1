import os

os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"

from PyQt6.QtWidgets import QApplication, QMainWindow
from gui import *
from grade_calculator import *
import sys

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = GradeCalculator()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()