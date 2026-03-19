from PyQt5.QtCore import Qt, QTimer, QTime, QLocale
from PyQt5.QtGui import QDoubleValidator, QIntValidator, QFont # comprobar los tipos de los valores de entrada
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout, QGridLayout,
       QGroupBox, QRadioButton,
    QPushButton, QLabel, QListWidget, QLineEdit, QSizePolicy)
     
from instr import *




class FinalWin(QWidget):
   def __init__(self, exp):
       ''' la ventana en donde se realizan las preguntas '''
       super().__init__()




       # obteniendo los datos sobre el experimento
       self.exp = exp




       # creando y configurando elementos gráficos
       self.initUI()




       # establece la apariencia de la ventana (etiqueta, tamaño, ubicación)
       self.set_appear()
     
       # inicio:
       self.show()



# este método se encarga de calcular el índice de Ruffier y determinar el rendimiento cardíaco del sujeto según su edad y los resultados de las pruebas, devolviendo una cadena con el resultado del diagnóstico
   def results(self):
       if self.exp.age < 7:
           self.index = 0
           return "no hay datos para esta edad"
       self.index = (4 * (int(self.exp.t1) + int(self.exp.t2) + int(self.exp.t3)) - 200) / 10
       if self.exp.age == 7 or self.exp.age == 8:
           if self.index >= 21:
               return txt_res1
           elif self.index < 21 and self.index >= 17:
               return txt_res2
           elif self.index < 17 and self.index >= 12:
               return txt_res3
           elif self.index < 12 and self.index >= 6.5:
               return txt_res4
           else:
               return txt_res5
       if self.exp.age == 9 or self.exp.age == 10:
           if self.index >= 19.5:
               return txt_res1
           elif self.index < 19.5 and self.index >= 15.5:
               return txt_res2
           elif self.index < 15.5 and self.index >= 10.5:
               return txt_res3
           elif self.index < 10.5 and self.index >= 5:
               return txt_res4
           else:
               return txt_res5
       if self.exp.age == 11 or self.exp.age == 12:
           if self.index >= 18:
               return txt_res1
           elif self.index < 18 and self.index >= 14:
               return txt_res2
           elif self.index < 14 and self.index >= 9:
               return txt_res3
           elif self.index < 9 and self.index >= 3.5:
               return txt_res4
           else:
               return txt_res5
       if self.exp.age == 13 or self.exp.age == 14:
           if self.index >= 16.5:
               return txt_res1
           elif self.index < 16.5 and self.index >= 12.5:
               return txt_res2
           elif self.index < 12.5 and self.index >= 7.5:
               return txt_res3
           elif self.index < 7.5 and self.index >= 2:
               return txt_res4
           else:
               return txt_res5
       if self.exp.age >= 15:
           if self.index >= 15:
               return txt_res1
           elif self.index < 15 and self.index >= 11:
               return txt_res2
           elif self.index < 11 and self.index >= 6:
               return txt_res3
           elif self.index < 6 and self.index >= 0.5:
               return txt_res4
           else:
               return txt_res5



# este método se encarga de crear y configurar los elementos gráficos de la ventana de resultados, incluyendo etiquetas para mostrar el índice de Ruffier y el rendimiento cardíaco del sujeto, y organizarlos en un diseño vertical
   def initUI(self):
       ''' crea elementos gráficos '''
       self.work_text = QLabel(txt_workheart + self.results())
       self.index_text = QLabel(txt_index + str(self.index))


       self.index_text.setWordWrap(True)
       self.work_text.setWordWrap(True)
       self.index_text.setFont(QFont("Segoe UI", 20, QFont.Bold))
       self.work_text.setFont(QFont("Segoe UI", 14))
       self.work_text.setAlignment(Qt.AlignCenter)
       self.index_text.setAlignment(Qt.AlignCenter)
       self.index_text.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
       self.work_text.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
       self.index_text.setMinimumWidth(650)
       self.work_text.setMinimumWidth(650)
       self.index_text.setMaximumWidth(900)
       self.work_text.setMaximumWidth(900)




       self.layout_line = QVBoxLayout()
       self.layout_line.setContentsMargins(40, 40, 40, 40)
       self.layout_line.setSpacing(18)
       self.layout_line.addStretch(1)
       self.layout_line.addWidget(self.index_text)
       self.layout_line.addWidget(self.work_text)
       self.layout_line.addStretch(1)
       self.setLayout(self.layout_line)




   ''' establece la apariencia de la ventana (etiqueta, tamaño, ubicación) '''
   def set_appear(self):
       self.setWindowTitle(txt_finalwin)
       self.resize(win_width, win_height)
       self.move(win_x, win_y)
       self.setMinimumSize(700, 420)







