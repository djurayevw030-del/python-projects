import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("MINI LOYXA")
oyna.resize(300, 300)

labal = QLabel("", oyna)
labal.move(10, 70)
labal.resize(300, 30)

username = QLabel(oyna)
username.move(10, 70)

password = QLabel(oyna)
password.move(10, 110)sjhdjhsjhdshdjshdshdjshdjshj