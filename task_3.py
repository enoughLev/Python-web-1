import sys

from PyQt6.QtWidgets import QPushButton, QWidget, QCheckBox, QLabel, QLineEdit, QLCDNumber, QApplication
from PyQt6.QtCore import Qt

class CheckWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(400, 400, 400, 400)
        self.setWindowTitle("Check the box")

        self.btn = QPushButton("Secret button", self)
        self.btn.resize(self.btn.sizeHint())
        self.btn.move(100, 100)
        self.btn.clicked.connect(self.secretButton)
        self.btn.hide()

        self.check_1 = QCheckBox(self)
        self.check_1.move(100, 125)
        self.check_1.stateChanged.connect(self.changeEvnt)

        self.label = QLabel(self)
        self.label.setText("What is here?")
        self.label.resize(self.label.sizeHint())
        self.label.move(100, 175)
        self.label.hide()

        self.check_2 = QCheckBox(self)
        self.check_2.move(100, 200)
        self.check_2.stateChanged.connect(self.changeEvnt)

        self.qLCD = QLCDNumber(self)
        self.qLCD.move(100, 250)
        self.qLCD.resize(self.qLCD.sizeHint())
        self.qLCD.hide()

        self.check_3 = QCheckBox(self)
        self.check_3.move(100, 275)
        self.check_3.stateChanged.connect(self.changeEvnt)

    def changeEvnt(self, state):
        state = Qt.CheckState(state)
        sender = self.sender()
        if sender == self.check_1:
            if state == Qt.CheckState.Checked:
                self.btn.show()
            else: self.btn.hide()
        if sender == self.check_2:
            if state == Qt.CheckState.Checked:
                self.label.show()
            else: self.label.hide()
        if sender == self.check_3:
            if state == Qt.CheckState.Checked:
                self.qLCD.show()
            else: self.qLCD.hide()

    def secretButton(self):
        self.check_1.hide()
        self.check_2.hide()
        self.check_3.hide()
        self.btn.hide()
        self.qLCD.hide()
        self.label.hide()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calc = CheckWidget()
    calc.show()
    sys.exit(app.exec())
