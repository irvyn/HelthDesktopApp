from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QHBoxLayout, QVBoxLayout,
    QGroupBox, QRadioButton,
    QPushButton, QLabel, QListWidget, QLineEdit
    )
from instr import *
from second_win import *

class MainWin(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.connects()
        self.set_appear()
        self.show()
    def initUI(self):
        self.btn_nxt = QPushButton(txt_nxt,self)
        self.lbl_hello = QLabel(txt_hello)
        self.lbl_inst = QLabel(txt_inst)
        self.layout_line = QVBoxLayout()
        self.layout_line.addWidget(self.lbl_hello, alignment = Qt.AlignLeft)
        self.layout_line.addWidget(self.lbl_inst, alignment = Qt.AlignLeft)
        self.layout_line.addWidget(self.btn_nxt, alignment = Qt.AlignCenter)
        self.setLayout(self.layout_line)
    def next_click(self):
        # self.tw = TestWin()
        self.hide()
    def connects(self):
        self.btn_nxt.clicked.connect(self.next_click)
    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x,win_y)

app = QApplication([])
mw = MainWin()
app.exec_()