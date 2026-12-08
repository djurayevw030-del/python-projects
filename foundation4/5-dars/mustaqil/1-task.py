import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("shunchaki")
oyna.resize(300, 300)

labal = QLabel("", oyna)
labal.move(10,140)

name = QLineEdit(oyna)
name.move(10,10)
name.setPlaceholderText("First name")

surname = QLineEdit(oyna)
surname.move(10, 40)
surname.setPlaceholderText("Last name")

number = QLineEdit(oyna)
number.move(10, 70)
number.setPlaceholderText("Phone number")

btn = QPushButton("Add new contact",oyna)
btn.move(10, 100)

oyna.show()
sys.exit(app.exec_())