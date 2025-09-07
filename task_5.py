import sys

from PyQt6.QtWidgets import QPlainTextEdit, QWidget, QCheckBox, QLabel, QLineEdit, QLCDNumber, QApplication
class MenuAdder(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 700, 700)
        self.setWindowTitle("Cafe Menu")

        self.cola_label = QLabel("Coka-Cola, $5", self)
        self.cola_label.resize(self.cola_label.sizeHint())
        self.cola_label.move(150, 100)

        self.burger_label = QLabel("Cheese Burger, $7", self)
        self.burger_label.resize(self.burger_label.sizeHint())
        self.burger_label.move(350, 100)

        self.french_label = QLabel("French fries, $3", self)
        self.french_label.resize(self.french_label.sizeHint())
        self.french_label.move(500, 100)

        self.check_cola = QCheckBox(self)
        self.check_cola.move(130, 100)
        self.check_cola.stateChanged.connect(self.ChooseFood)

        self.check_burger = QCheckBox(self)
        self.check_burger.move(330, 100)
        self.check_burger.stateChanged.connect(self.ChooseFood)

        self.check_french = QCheckBox(self)
        self.check_french.move(470, 100)
        self.check_french.stateChanged.connect(self.ChooseFood)

        self.cheque = QPlainTextEdit(self)
        self.cheque.move(100, 200)
        self.cheque.resize(500, 300)



    def ChooseFood(self):
        sender = self.sender()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    menu = MenuAdder()
    menu.show()
    sys.exit(app.exec())