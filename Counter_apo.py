import sys
from PyQt6.QtWidgets import (QApplication,QWidget,QLabel,QPushButton,QHBoxLayout,QVBoxLayout)
from PyQt6.QtCore import Qt
app=QApplication(sys.argv)
window=QWidget()
window.setWindowTitle("Counter App")
count=0
label1=QLabel("Counter App")
label1.setAlignment(Qt.AlignmentFlag.AlignHCenter)
label1.setStyleSheet("font-size: 50px; font-weight: bold;")
label=QLabel("0")
label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
label.setStyleSheet("font-size: 24px;")
def add():
    global count
    count+=1
    label.setText(str(count))
def sub():
    global count
    if count==0:
        return None
    else:
        count-=1
    label.setText(str(count))
Add_button=QPushButton("+")
Sub_button=QPushButton("-")
Add_button.clicked.connect(add)
Sub_button.clicked.connect(sub)
layout=QHBoxLayout()
layout.addWidget(Add_button)
layout.addWidget(label)
layout.addWidget(Sub_button)
main_layout=QVBoxLayout()
main_layout.addWidget(label1)
main_layout.addStretch()
main_layout.addLayout(layout)
main_layout.addStretch()
window.setLayout(main_layout)
window.show()
sys.exit(app.exec())
