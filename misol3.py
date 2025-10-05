import string
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QTextEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)
class EditText(QWidget):
    def __init__(self):
        super().__init__()
        
        self.text = QTextEdit()
        self.setStyleSheet("font-size : 20px")

        self.text_label1 = QLabel("So'zlar soni:")
        self.text_label1_count = QLabel("")

        self.text_label2 = QLabel("Harflar soni:")
        self.text_label2_count = QLabel("")

        self.text_label3 = QLabel("Belgilar soni:")
        self.text_label3_count = QLabel("")

        self.edit_text_btn = QPushButton("HISOBLASH")

        self.clean_btn = QPushButton("tozalash")

        self.Hbox1 = QHBoxLayout()
        self.Hbox2 = QHBoxLayout()
        self.Hbox3 = QHBoxLayout()

        self.Hbox1.addWidget(self.text_label1)
        self.Hbox1.addWidget(self.text_label1_count)

        self.Hbox2.addWidget(self.text_label2)
        self.Hbox2.addWidget(self.text_label2_count)

        self.Hbox3.addWidget(self.text_label3)
        self.Hbox3.addWidget(self.text_label3_count)

        self.Vbox = QVBoxLayout()


        self.Vbox.addWidget(self.text)
        self.Vbox.addLayout(self.Hbox1)
        self.Vbox.addLayout(self.Hbox2)
        self.Vbox.addLayout(self.Hbox3)
        self.Vbox.addWidget(self.edit_text_btn)
        self.Vbox.addWidget(self.clean_btn)

        self.setLayout(self.Vbox)

        self.edit_text_btn.clicked.connect(self.editTXT)
        self.clean_btn.clicked.connect(self.clean)

        self.show()

    def editTXT(self):
        input_text = self.text.toPlainText()

        wodrs_count = len(input_text.split())
        letters_count = sum(1 for letter in input_text if letter.isalpha())
        punctuation_count = sum(1 for letter in input_text if letter in string.punctuation)

        self.text_label1_count.setText(str(wodrs_count))
        self.text_label2_count.setText(str(letters_count))
        self.text_label3_count.setText(str(punctuation_count))

    def clean(self):
        self.text.clear()
        self.text_label1_count.clear()
        self.text_label2_count.clear()
        self.text_label3_count.clear()

app = QApplication([])

win = EditText()

app.exec_()