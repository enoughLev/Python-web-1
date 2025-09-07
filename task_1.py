import sys

from PyQt6.QtWidgets import QWidget, QApplication, QPushButton, QLineEdit

class Swapper(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(700, 400, 500, 200)
        self.setWindowTitle("Swapper program")

        self.btn = QPushButton("-->", self)
        self.btn.resize(self.btn.sizeHint())
        self.btn.move(220, 125)
        self.btn.clicked.connect(self.swap)

        self.first_line = QLineEdit(self)
        self.first_line.move(90, 75)

        self.second_line = QLineEdit(self)
        self.second_line.move(290, 75)

    def swap(self):
        var1 = self.first_line.text()
        var2 = self.second_line.text()
        self.first_line.setText(var2)
        self.second_line.setText(var1)
        if self.btn.text() == "-->":
            self.btn.setText("<--")
        else:
            self.btn.setText("-->")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    sw = Swapper()
    sw.show()
    sys.exit(app.exec())
