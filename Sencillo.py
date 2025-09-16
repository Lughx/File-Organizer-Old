import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow, QApplication

class PruebaGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Prueba.ui", self)

if __name__ == "__name__":
    app = QApplication(sys.argv)
    GUI = PruebaGUI()
    GUI.show()
    sys.exit(app.exec_())