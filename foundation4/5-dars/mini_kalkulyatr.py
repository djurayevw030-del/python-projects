import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("MINI CALCULATOR")
oyna.resize(300, 300)

labal = QLabel("", oyna)
labal.move(10,70)
labal.resize(300, 30)

text = QLineEdit(oyna)
text.move(10, 10)

btn = QPushButton(oyna)
btn.move(10, 40)

def click():
    amal = text.text().split(" ")
    amal[0] = int(amal[0])
    amal[2] = int(amal[2])
    print(amal)
    if amal[1] == "/":
        labal.setText((f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] / amal[2]}"))
    elif amal[1] == "*":
        labal.setText((f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] * amal[2]}"))
    elif amal[1] == "+":
        labal.setText((f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] + amal[2]}"))
    elif amal[1] == "-":
        labal.setText((f"{amal[0]} {amal[1]} {amal[2]} = {amal[0] - amal[2]}"))

btn.clicked.connect(click)
oyna.show()
sys.exit(app.exec_())