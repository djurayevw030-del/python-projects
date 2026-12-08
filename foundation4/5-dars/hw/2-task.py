import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Juft sonlar")
oyna.resize(300, 300)

sonlar = QLineEdit(oyna)
sonlar.move(10,10)
sonlar.setPlaceholderText("SONLARNI KIRITING!")

btn = QPushButton("JUFT SONLAR CHIQARISH",oyna)
btn.move(10,40)

label = QLabel("", oyna)
label.move(10, 70)
label.resize(250, 100)

def juft():
    number = sonlar.text().split()

    natija = ""

    for i in number:
        i = int(i)

        if i % 2 == 0:
            natija += str(i) + " "

    label.setText(natija)

btn.clicked.connect(juft)
oyna.show()
sys.exit(app.exec_())