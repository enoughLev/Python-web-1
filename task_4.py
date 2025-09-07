import sys

from PyQt6.QtWidgets import QPushButton, QWidget, QLineEdit, QApplication


class MorseCoder(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(100, 300, 1500, 300)
        self.setWindowTitle("Morse coder")

        self.CODE = {'A': '.-', 'B': '-...', 'C': '-.-.',
            'D': '-..', 'E': '.', 'F': '..-.',
            'G': '--.', 'H': '....', 'I': '..',
            'J': '.---', 'K': '-.-', 'L': '.-..',
            'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.',
            'S': '...', 'T': '-', 'U': '..-',
            'V': '...-', 'W': '.--', 'X': '-..-',
            'Y': '-.--', 'Z': '--..'
            }

        self.x = 100
        self.y = 100
        for key in self.CODE:
            self.btn = QPushButton(self)
            self.btn.setText(f"{key}")
            self.btn.resize(self.btn.sizeHint())
            self.btn.move(self.x, self.y)
            self.btn.clicked.connect(self.coder)
            self.x += 50

        self.line_ed = QLineEdit(self)
        self.line_ed.move(150, 150)
        self.line_ed.resize(1200, 30)

    def coder(self):
        sender = self.sender()
        text = self.line_ed.text() + self.CODE.get(sender.text())
        self.line_ed.setText(text)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    morse = MorseCoder()
    morse.show()
    sys.exit(app.exec())