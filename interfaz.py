from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QSpinBox,
    QPushButton,
    QVBoxLayout,
    QListWidget,
    QMessageBox
)

from tarea import Tarea, agregar_tarea
from planificador import Planificador
from graficos import graficar
import time

class Interfaz(QWidget):

    def __init__(self):
        super().__init__()

        self.tareas = []

        self.setWindowTitle("Distribucion de tareas")
        self.resize(600, 500)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Cantidad de computadores"))

        self.cantidad = QSpinBox()
        self.cantidad.setMinimum(1)
        layout.addWidget(self.cantidad)

        layout.addWidget(QLabel("Duracion de la tarea"))

        self.duracion = QSpinBox()
        self.duracion.setRange(1, 1000)
        layout.addWidget(self.duracion)

        boton_agregar = QPushButton("Agregar tarea")
        boton_agregar.clicked.connect(self.agregar)
        layout.addWidget(boton_agregar)

        boton_limpiar = QPushButton("Limpiar tareas")
        boton_limpiar.clicked.connect(self.limpiar)
        layout.addWidget(boton_limpiar)

        self.lista = QListWidget()
        layout.addWidget(self.lista)

        boton_greedy = QPushButton("Ejecutar Greedy")
        boton_greedy.clicked.connect(self.ejecutar_greedy)
        layout.addWidget(boton_greedy)

        boton_resolver_fuerza_bruta = QPushButton("Ejecutar Fuerza Bruta")
        boton_resolver_fuerza_bruta.clicked.connect(self.ejecutar_resolver_fuerza_bruta)
        layout.addWidget(boton_resolver_fuerza_bruta)

        self.resultado = QLabel("Resultados")
        layout.addWidget(self.resultado)

        self.setLayout(layout)

    def limpiar(self):
        self.tareas.clear()
        self.lista.clear()
        self.resultado.setText("resultados")


    def agregar(self):

        duracion = self.duracion.value()

        tarea = Tarea(len(self.tareas) + 1, duracion)

        agregar_tarea(self.tareas, tarea)

        self.lista.clear()

        for tarea in self.tareas:
            self.lista.addItem(str(tarea.duracion))


    def ejecutar_greedy(self):

        m = self.cantidad.value()

        planificador = Planificador(self.tareas, m)


        #tomamos el tiempo

        inicio = time.perf_counter()
        computadores = planificador.greedy()
        fin = time.perf_counter()

        tiempo_de_ejecucion = fin - inicio

        texto = ""
        tiempo_total = 0

        for computador in computadores:

            texto += "Computador " + str(computador.id) + "\n"

            for tarea in computador.tareas:
                texto += "tarea_tiempo:" + str(tarea.duracion) + " " + "-" + " "

            texto += "\nCarga: " + str(computador.carga)
            texto += "\n\n"

            if computador.carga > tiempo_total:
                tiempo_total = computador.carga

        texto += "Tiempo total: " + str(tiempo_total)
        texto += "\nTiempo de ejecucion total: " + str(tiempo_de_ejecucion) + " segundos"

        self.resultado.setText(texto)
        graficar(computadores, "Greedy")

    def ejecutar_resolver_fuerza_bruta(self):

        m = self.cantidad.value()

        n= len(self.tareas)

        combinaciones = m ** n
        if combinaciones > 100000:
            QMessageBox.warning(self, "Advertencia", "Demasiadas combinaciones para fuerza bruta")
            return

        planificador = Planificador(self.tareas, m)


        #tomamos el tiempo

        inicio = time.perf_counter()
        computadores = planificador.resolver_fuerza_bruta()
        fin = time.perf_counter()

        tiempo_de_ejecucion = fin - inicio

        texto = ""
        tiempo_total = 0

        for computador in computadores:

            texto += "Computador " + str(computador.id) + "\n"

            for tarea in computador.tareas:
                texto += "tarea_tiempo:" + str(tarea.duracion) + " " + "-" + " "

            texto += "\nCarga: " + str(computador.carga)
            texto += "\n\n"

            if computador.carga > tiempo_total:
                tiempo_total = computador.carga

        texto += "Tiempo total: " + str(tiempo_total)
        texto += "\nTiempo de ejecucion total: " + str(tiempo_de_ejecucion) + " segundos"

        self.resultado.setText(texto)
        graficar(computadores, "exhaustivo")
