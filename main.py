""" from tarea import Tarea, agregar_tarea
from planificador import Planificador

tareas = []

pcs = int(input("cantidad de computadores: "))
n = int(input("cantidad de tareas"))

for i in range(n):
    duracion = int(input("ingrese duracion de la tarea"))
    tarea = Tarea(i+1, duracion)
    agregar_tarea(tareas, tarea)
    print(f"{tarea.duracion}, numero: {i}")

planificador = Planificador(tareas, pcs)
computadores = planificador.greedy()
tiempo_total = 0

print("------------prueba")
for tarea in tareas:
    print(tarea.duracion)

print("--------------fin prueba")
for computador in computadores:
    print("computador:", computador.id)

    for tarea in computador.tareas:
        print("Tarea:", tarea.id, "duracion:", tarea.duracion)

    print("carga total:", computador.carga)
    print("-----")

    if computador.carga > tiempo_total:
        tiempo_total = computador.carga
print("tiempo de finalizacion", tiempo_total)
"""

from PyQt6.QtWidgets import QApplication
from interfaz import Interfaz

app = QApplication([])

ventana = Interfaz()
ventana.show()

app.exec()