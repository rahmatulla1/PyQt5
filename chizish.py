from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout
)
class PointStar(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("KV Chizish")
        self.input = QLineEdit() 
        self.pointBTN = QPushButton("Chizish")
        self.showPoint = QLabel("""




""")
        self.showPoint.setAlignment(Qt.AlignCenter)

        self.VBox = QVBoxLayout(self)

        self.VBox.addWidget(self.input)
        self.VBox.addWidget(self.pointBTN)
        self.VBox.addWidget(self.showPoint)

        self.setLayout(self.VBox)

        self.pointBTN.clicked.connect(self.clickBtn)

        self.show()

    def clickBtn(self):
        setStr =""
        number = int(self.input.text())
        for _ in range(number):
            setStr = setStr + ("* " * number + "\n")
        self.showPoint.setText(setStr)

app = QApplication([])

win  = PointStar()

app.exec_()

