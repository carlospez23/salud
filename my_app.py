from PyQt5.QtCore import Qt, QTimer, QTime, QLocale
from PyQt5.QtGui import QDoubleValidator, QIntValidator, QFont # comprobar los tipos de los valores de entrada
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout, QGridLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)




from instr import *
from second_win import *
     
class MainWin(QWidget):
   def __init__(self):
       ''' la ventana en donde se encuentra el saludo  '''
       super().__init__()




       # establece la apariencia de la ventana (etiqueta, tamaño, ubicación)
       self.set_appear()




       # creando y configurando elementos gráficos
       self.initUI()




       #establece la conexión entre los elementos
       self.connects()




       # inicio:
       self.show()



## Aquí se definen los textos, tamaños y posiciones de los elementos gráficos
   def initUI(self):
       ''' crea elementos gráficos '''
       self.btn_next = QPushButton(txt_next)
       self.hello_text = QLabel(txt_hello)
       self.instruction = QLabel(txt_instruction)


       self.hello_text.setWordWrap(True)
       self.instruction.setWordWrap(True)
       self.hello_text.setFont(QFont("Segoe UI", 22, QFont.Bold))
       self.instruction.setFont(QFont("Segoe UI", 12))
       self.btn_next.setFont(QFont("Segoe UI", 12, QFont.Bold))
       self.btn_next.setMinimumHeight(44)
       self.btn_next.setMinimumWidth(220)




       self.layout = QVBoxLayout()
       self.layout.setContentsMargins(40, 30, 40, 30)
       self.layout.setSpacing(18)
       self.layout.addWidget(self.hello_text, alignment = Qt.AlignLeft)
       self.layout.addWidget(self.instruction, alignment = Qt.AlignLeft)
       self.layout.addWidget(self.btn_next, alignment = Qt.AlignCenter)        
       self.setLayout(self.layout)



## Aquí se definen las funciones de los botones y otras conexiones entre los elementos gráficos 
   def next_click(self):
       self.tw = TestWin()
       self.hide()
   def connects(self):
       self.btn_next.clicked.connect(self.next_click)




   ''' establece la apariencia de la ventana (etiqueta, tamaño, ubicación) '''
   def set_appear(self):
       self.setWindowTitle(txt_title)
       self.resize(win_width, win_height)
       self.move(win_x, win_y)
       self.setMinimumSize(900, 560)



# Aquí se definen las funciones para calcular el índice de Ruffier y el rendimiento cardíaco, así como la función para mostrar los resultados en la ventana final
def main():
   app = QApplication([])
   app.setStyleSheet("""
       QWidget {
           background-color: #121212;
           color: #EAEAEA;
       }
       QLabel {
           color: #F2F2F2;
       }
       QLineEdit {
           background-color: #1C1C1C;
           color: #F5F5F5;
           border: 1px solid #3B3B3B;
           border-radius: 8px;
           padding: 8px;
           selection-background-color: #5A5A5A;
       }
       QPushButton {
           background-color: #2A2A2A;
           color: #F5F5F5;
           border: 1px solid #4A4A4A;
           border-radius: 10px;
           padding: 8px 14px;
       }
       QPushButton:hover {
           background-color: #343434;
       }
       QPushButton:pressed {
           background-color: #202020;
       }
       QGroupBox {
           border: 1px solid #3B3B3B;
           border-radius: 10px;
           margin-top: 12px;
           padding-top: 12px;
           font-weight: 600;
       }
       QGroupBox::title {
           subcontrol-origin: margin;
           left: 10px;
           padding: 0 4px;
       }
   """)
   mw = MainWin()
   app.exec_()




main()



