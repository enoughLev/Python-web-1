import sys

from PyQt6.QtWidgets import QPushButton, QWidget, QLabel, QLineEdit, QLCDNumber, QApplication


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(400, 400, 400, 400)
        self.setWindowTitle("Calculator")

        self.btn = QPushButton("Calculate", self)
        self.btn.resize(self.btn.sizeHint())
        self.btn.clicked.connect(self.calculate)
        self.btn.move(175, 200)

        self.input = QLineEdit(self)
        self.input.move(150, 150)

        self.answer = QLabel(self)
        self.answer.move(150, 250)
        self.answer.resize(125, 20)

        self.count = 0

    def calculate(self):
        self.count = eval(self.input.text())
        self.answer.setText(f"Ответ: {self.count}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec())