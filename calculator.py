from PyQt5.QtWidgets import(
    QLineEdit,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QWidget,
    QApplication
)
style_number = """
    font-size : 15px;
    border-radius : 5px;
    background-color: #1e1e1e;
    height: 30px;
    color : white;
"""

style_out_number = """
    height: 30px;
    font-size : 15px;
    border-radius : 5px;
    background-color: #1e1e1e;
    color : orange;
"""
style_top = """
    height: 30px;
    font-size : 15px;
    border-radius : 5px;
    background-color: #1e1e1e;
    color : orange;
"""

class Calculator(QWidget):
    def __init__(self, ):
        super().__init__()

        self.setFixedSize(300,300)
        self.setStyleSheet("background-color:black;")

        self.all_show = QLineEdit()
        self.all_show.setStyleSheet("border : none; color:white;")
        self.all_show.setReadOnly(True)

        self.btn_1 = QPushButton("1") 
        self.btn_1.setStyleSheet(style_number)

        self.btn_2 = QPushButton("2") 
        self.btn_2.setStyleSheet(style_number)
        
        self.btn_3 = QPushButton("3") 
        self.btn_3.setStyleSheet(style_number)

        self.btn_4 = QPushButton("4") 
        self.btn_4.setStyleSheet(style_number)

        self.btn_5 = QPushButton("5") 
        self.btn_5.setStyleSheet(style_number)

        self.btn_6 = QPushButton("6") 
        self.btn_6.setStyleSheet(style_number)

        self.btn_7 = QPushButton("7") 
        self.btn_7.setStyleSheet(style_number)

        self.btn_8 = QPushButton("8") 
        self.btn_8.setStyleSheet(style_number)

        self.btn_9 = QPushButton("9") 
        self.btn_9.setStyleSheet(style_number)

        self.btn_0 = QPushButton("0") 
        self.btn_0.setStyleSheet(style_number)

        self.remove_all = QPushButton("CE")
        self.remove_all.setStyleSheet(style_top)

        self.C_btn = QPushButton("C")
        self.C_btn.setStyleSheet(style_top)

        self.back_btn = QPushButton("BAck")
        self.back_btn.setStyleSheet(style_top)

        
        self.dividing_btn = QPushButton("/")
        self.dividing_btn.setStyleSheet(style_out_number)

        self.multiplying_btn = QPushButton("X")
        self.multiplying_btn.setStyleSheet(style_out_number)

        self.add_btn = QPushButton("+")
        self.add_btn.setStyleSheet(style_out_number)

        self.subtraction_btn = QPushButton("-")
        self.subtraction_btn.setStyleSheet(style_out_number)

        self.sqrt_btn = QPushButton("√")
        self.sqrt_btn.setStyleSheet(style_out_number)
        
        self.pow_btn = QPushButton("x²")
        self.pow_btn.setStyleSheet(style_out_number)

        self.equal_btn = QPushButton("=")
        self.equal_btn.setStyleSheet(style_top)
        self.equal_btn.setFixedSize(50,70)

        self.dot_btn = QPushButton(".")
        self.dot_btn.setStyleSheet(style_out_number)

        self.modul_btn = QPushButton("+/-")
        self.modul_btn.setStyleSheet(style_out_number)


        self.row_1 = QHBoxLayout()
        self.row_2 = QHBoxLayout()
        self.row_3 = QHBoxLayout()
        self.row_4 = QHBoxLayout()
        self.row_4_1 = QHBoxLayout()
        self.row_4_2 = QHBoxLayout()
        self.Hrow_4 = QVBoxLayout()

        self.row_1.addWidget(self.back_btn)
        self.row_1.addWidget(self.remove_all)
        self.row_1.addWidget(self.C_btn)

        self.row_2.addWidget(self.btn_7)
        self.row_2.addWidget(self.btn_8)
        self.row_2.addWidget(self.btn_9)
        self.row_2.addWidget(self.dividing_btn)
        self.row_2.addWidget(self.sqrt_btn)

        self.row_3.addWidget(self.btn_4)
        self.row_3.addWidget(self.btn_5)
        self.row_3.addWidget(self.btn_6)
        self.row_3.addWidget(self.multiplying_btn)
        self.row_3.addWidget(self.pow_btn)

        self.row_4_1.addWidget(self.btn_1)
        self.row_4_1.addWidget(self.btn_2)
        self.row_4_1.addWidget(self.btn_3)
        self.row_4_1.addWidget(self.subtraction_btn)

        self.row_4_2.addWidget(self.btn_0)
        self.row_4_2.addWidget(self.modul_btn)
        self.row_4_2.addWidget(self.dot_btn)
        self.row_4_2.addWidget(self.add_btn)

        self.Hrow_4.addLayout(self.row_4_1)
        self.Hrow_4.addLayout(self.row_4_2)

        self.row_4.addLayout(self.Hrow_4)
        self.row_4.addWidget(self.equal_btn)

        self.VBox = QVBoxLayout()

        self.VBox.addWidget(self.all_show)
        self.VBox.addLayout(self.row_1)
        self.VBox.addLayout(self.row_2)
        self.VBox.addLayout(self.row_3)
        self.VBox.addLayout(self.row_4)

        self.btn_0.clicked.connect(self.click)

        self.setLayout(self.VBox)

        self.show() 

        

app = QApplication([])

win = Calculator()

app.exec_()