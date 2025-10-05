from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout
)
class sortEvenNumber(QWidget):
    def __init__(self, ):
        super().__init__()

        self.input = QLineEdit()
        self.move_btn = QPushButton("JUft sonnlarni chiqarish")
        self.clean_btn = QPushButton("Tozalash")
        self.prtn_lebal = QLabel("")

        self.prtn_lebal.setStyleSheet("padding:25px ")
        self.prtn_lebal.setAlignment(Qt.AlignCenter)

        self.vbox = QVBoxLayout()

        self.vbox.addWidget(self.input) 
        self.vbox.addWidget(self.move_btn) 
        self.vbox.addWidget(self.clean_btn) 
        self.vbox.addWidget(self.prtn_lebal) 

        self.setLayout(self.vbox)

        self.move_btn.clicked.connect(self.searchEvenNumber)
        self.clean_btn.clicked.connect(self.clean)

        self.show()

    def searchEvenNumber(self):
        intputText = self.input.text().split()
        intputText = [number for number in intputText if int(number)%2 == 0]
        intputText = " ".join(map(str, intputText))
        self.prtn_lebal.setText(intputText)


    def clean(self):
        self.input.clear()
        self.prtn_lebal.clear()

app = QApplication([])

win = sortEvenNumber()

app.exec_()