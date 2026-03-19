from PyQt5.QtCore import Qt, QTimer, QTime, QLocale
from PyQt5.QtGui import QDoubleValidator, QIntValidator, QFont # comprobar los tipos de los valores de entrada
from PyQt5.QtWidgets import (
       QApplication, QWidget,
    QHBoxLayout, QVBoxLayout, QGridLayout, QFormLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)




from instr import *
from final_win import *



## Aquí se definen las clases para la ventana de resultados y la ventana de pruebas, así como la clase para almacenar los datos del experimento
class Experiment():
   def __init__(self, age, test1, test2, test3):
       self.age = age
       self.t1 = test1
       self.t2 = test2
       self.t3 = test3



## Ventana de pruebas
class TestWin(QWidget):
   def __init__(self):
       ''' la ventana en donde se realizan las preguntas '''
       super().__init__()




       # creando y configurando elementos gráficos
       self.initUI()




       #establece la conexión entre los elementos
       self.connects()




       # establece la apariencia de la ventana (etiqueta, tamaño, ubicación)
       self.set_appear()
     
       # inicio:
       self.show()




   ''' establece la apariencia de la ventana (etiqueta, tamaño, ubicación) '''
   def set_appear(self):
       self.setWindowTitle(txt_title)
       self.resize(win_width, win_height)
       self.move(win_x, win_y)
       self.setMinimumSize(900, 560)



## Aquí se definen las funciones para configurar la apariencia de la ventana, crear los elementos gráficos, establecer las conexiones entre los elementos gráficos, y las funciones para los temporizadores de cada prueba
   def initUI(self):
       ''' crea elementos gráficos '''
       self.btn_next = QPushButton(txt_sendresults, self)
       self.btn_test1 = QPushButton(txt_starttest1, self)
       self.btn_test2 = QPushButton(txt_starttest2, self)
       self.btn_test3 = QPushButton(txt_starttest3, self)








       self.text_name = QLabel(txt_name)
       self.text_age = QLabel(txt_age)
       self.text_test1 = QLabel(txt_test1)
       self.text_test2 = QLabel(txt_test2)
       self.text_test3 = QLabel(txt_test3)
       self.text_timer = QLabel(txt_timer)
       self.text_timer.setFont(QFont("Times", 36, QFont.Bold))
       self.text_timer.setAlignment(Qt.AlignCenter)




       self.line_name = QLineEdit()
       self.line_name.setPlaceholderText(txt_hintname)




       self.line_age = QLineEdit()
       self.line_age.setPlaceholderText(txt_hintage)
       self.line_age.setValidator(QIntValidator(1, 120))




       self.line_test1 = QLineEdit()
       self.line_test1.setPlaceholderText(txt_hinttest1)
       self.line_test1.setValidator(QIntValidator(0, 300))




       self.line_test2 = QLineEdit()
       self.line_test2.setPlaceholderText(txt_hinttest2)
       self.line_test2.setValidator(QIntValidator(0, 300))




       self.line_test3 = QLineEdit()
       self.line_test3.setPlaceholderText(txt_hinttest3)
       self.line_test3.setValidator(QIntValidator(0, 300))

#este método se encarga de configurar la apariencia de los elementos gráficos, organizarlos en grupos y establecer el diseño de la ventana       
       for btn in (self.btn_test1, self.btn_test2, self.btn_test3, self.btn_next):
           btn.setFont(QFont("Segoe UI", 11, QFont.Bold))
           btn.setMinimumHeight(38)


       self.text_name.setFont(QFont("Segoe UI", 11, QFont.Bold))
       self.text_age.setFont(QFont("Segoe UI", 11, QFont.Bold))
       self.text_test1.setFont(QFont("Segoe UI", 10))
       self.text_test2.setFont(QFont("Segoe UI", 10))
       self.text_test3.setFont(QFont("Segoe UI", 10))
       self.text_test1.setWordWrap(True)
       self.text_test2.setWordWrap(True)
       self.text_test3.setWordWrap(True)


       person_group = QGroupBox("Datos del paciente")
       person_form = QFormLayout()
       person_form.addRow(self.text_name, self.line_name)
       person_form.addRow(self.text_age, self.line_age)
       person_group.setLayout(person_form)


       tests_group = QGroupBox("Prueba Ruffier")
       tests_layout = QVBoxLayout()
       tests_layout.setSpacing(10)
       tests_layout.addWidget(self.text_test1)
       tests_layout.addWidget(self.btn_test1, alignment = Qt.AlignLeft)
       tests_layout.addWidget(self.line_test1)
       tests_layout.addWidget(self.text_test2)
       tests_layout.addWidget(self.btn_test2, alignment = Qt.AlignLeft)
       tests_layout.addWidget(self.text_test3)
       tests_layout.addWidget(self.btn_test3, alignment = Qt.AlignLeft)
       tests_layout.addWidget(self.line_test2)
       tests_layout.addWidget(self.line_test3)
       tests_layout.addWidget(self.btn_next, alignment = Qt.AlignCenter)
       tests_group.setLayout(tests_layout)


       timer_group = QGroupBox("Temporizador")
       timer_layout = QVBoxLayout()
       timer_layout.addStretch(1)
       timer_layout.addWidget(self.text_timer)
       timer_layout.addStretch(1)
       timer_group.setLayout(timer_layout)




       self.l_line = QVBoxLayout()
       self.r_line = QVBoxLayout()
       self.h_line = QHBoxLayout()
       self.h_line.setContentsMargins(24, 20, 24, 20)
       self.h_line.setSpacing(16)


       self.l_line.setSpacing(12)
       self.r_line.setSpacing(12)
       self.l_line.addWidget(person_group)
       self.l_line.addWidget(tests_group)
       self.r_line.addWidget(timer_group)


       self.h_line.addLayout(self.l_line, 7)
       self.h_line.addLayout(self.r_line, 3)
       self.setLayout(self.h_line)



# este método se encarga de ocultar la ventana de pruebas, recopilar los datos ingresados por el usuario, crear una instancia de la clase Experiment con esos datos y mostrar la ventana de resultados
   def next_click(self):
       self.hide()
       age_value = int(self.line_age.text()) if self.line_age.text() else 0
       test1_value = self.line_test1.text() if self.line_test1.text() else "0"
       test2_value = self.line_test2.text() if self.line_test2.text() else "0"
       test3_value = self.line_test3.text() if self.line_test3.text() else "0"
       self.exp = Experiment(age_value, test1_value, test2_value, test3_value)
       self.fw = FinalWin(self.exp)



# este método se encarga de configurar los temporizadores para cada prueba, actualizando el texto del temporizador en la ventana de pruebas y deteniendo el temporizador cuando el tiempo se agota
   def timer_test(self):
       global time
       time = QTime(0, 0, 15)
       self.timer = QTimer()
       self.timer.timeout.connect(self.timer1Event)
       self.timer.start(1000)



# este método se encarga de configurar los temporizadores para cada prueba, actualizando el texto del temporizador en la ventana de pruebas y deteniendo el temporizador cuando el tiempo se agota
   def timer_sits(self):
       global time
       time = QTime(0, 0, 30)
       self.timer = QTimer()
       self.timer.timeout.connect(self.timer2Event)
       # una sentadilla en 1,5 segundos
       self.timer.start(1500)



# este método se encarga de configurar los temporizadores para cada prueba, actualizando el texto del temporizador en la ventana de pruebas y deteniendo el temporizador cuando el tiempo se agota
   def timer_final(self):
       global time
       time = QTime(0, 1, 0)
       self.timer = QTimer()
       self.timer.timeout.connect(self.timer3Event)
       self.timer.start(1000)



# estos métodos se encargan de actualizar el texto del temporizador en la ventana de pruebas, cambiando el color del texto según el tiempo restante y deteniendo el temporizador cuando el tiempo se agota
   def timer1Event(self):
       global time
       time = time.addSecs(-1)
       self.text_timer.setText(time.toString("hh:mm:ss"))
       self.text_timer.setFont(QFont("Times", 36, QFont.Bold))
       self.text_timer.setStyleSheet("color: rgb(0,0,0)")
       if time.toString("hh:mm:ss") == "00:00:00":
           self.timer.stop()



# estos métodos se encargan de actualizar el texto del temporizador en la ventana de pruebas, cambiando el color del texto según el tiempo restante y deteniendo el temporizador cuando el tiempo se agota
   def timer2Event(self):
       global time
       time = time.addSecs(-1)
       self.text_timer.setText(time.toString("hh:mm:ss")[6:8])
       self.text_timer.setStyleSheet("color: rgb(0,0,0)")
       self.text_timer.setFont(QFont("Times", 36, QFont.Bold))
       if time.toString("hh:mm:ss") == "00:00:00":
           self.timer.stop()



# estos métodos se encargan de actualizar el texto del temporizador en la ventana de pruebas, cambiando el color del texto según el tiempo restante y deteniendo el temporizador cuando el tiempo se agota
   def timer3Event(self):
       global time
       time = time.addSecs(-1)
       self.text_timer.setText(time.toString("hh:mm:ss"))
       if int(time.toString("hh:mm:ss")[6:8]) >= 45:
           self.text_timer.setStyleSheet("color: rgb(0,255,0)")
       elif int(time.toString("hh:mm:ss")[6:8]) <= 15:
           self.text_timer.setStyleSheet("color: rgb(0,255,0)")
       else:
           self.text_timer.setStyleSheet("color: rgb(0,0,0)")
       self.text_timer.setFont(QFont("Times", 36, QFont.Bold))
       if time.toString("hh:mm:ss") == "00:00:00":
           self.timer.stop()



# este método se encarga de establecer las conexiones entre los botones y las funciones correspondientes para cada botón en la ventana de pruebas
   def connects(self):
       self.btn_next.clicked.connect(self.next_click)
       self.btn_test1.clicked.connect(self.timer_test)
       self.btn_test2.clicked.connect(self.timer_sits)
       self.btn_test3.clicked.connect(self.timer_final)



