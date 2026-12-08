import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("ilik yaratgan oynam")
oyna.resize(400, 300)

label = QLabel("mening ismim SHOHJAHON", oyna)
label.move(50, 100)

oyna.show()
sys.exit(app.exec_())