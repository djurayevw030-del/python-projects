import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Kvadrat chiqarish")
oyna.resize(300, 300)

olcham = QLineEdit(oyna)
olcham.move(10,10)
olcham.setPlaceholderText("O'LCHAMNI KIRITING!")

btn = QPushButton("CHIQARISH", oyna)
btn.move(10, 40)

label = QLabel("",oyna)
label.move(10, 70)
label.resize(100,100)

def kvadrat_chiqarish():
    son = int(olcham.text())

    natija = ""
    for i in range(son):
        natija += "*" * son + "\n"

    label.setText(natija)

btn.clicked.connect(kvadrat_chiqarish)
oyna.show()
sys.exit(app.exec_())