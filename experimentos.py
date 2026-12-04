import time
import random
import matplotlib.pyplot as plt

from tarea import Tarea, agregar_tarea
from planificador import Planificador

cantidades = [2,4,6,8,10,12]

tiempos_greedy = []
tiempos_fuerza_burta = []

cargas_greedy = []
cargas_bruta = []

m = 3
random.seed(42)

for n in cantidades:
    tareas = []

    for i in range(n):
        duracion = random.randint(1, 20)
        tarea = Tarea(i+1, duracion)
        agregar_tarea(tareas, tarea)

    planificador = Planificador(tareas, m)

    #le calculamos el tiempor a greedy
    inicio = time.perf_counter()
    greedy = planificador.greedy()
    fin = time.perf_counter()

    tiempos_greedy.append(fin-inicio)

    #buscamos la mayor carga de greedy ANTES de ejecutar fuerza bruta
    mayor_greedy = 0
    for computador in greedy:
        if computador.carga > mayor_greedy:
            mayor_greedy = computador.carga
    cargas_greedy.append(mayor_greedy)

    #le calculamos el tiempo a fuerza bruta
    inicio = time.perf_counter()
    bruta = planificador.resolver_fuerza_bruta()
    fin = time.perf_counter()

    tiempos_fuerza_burta.append(fin-inicio)

    #buscamos la mayor carga a bruta
    mayor_bruta = 0
    for computador in bruta:
        if computador.carga > mayor_bruta:
            mayor_bruta = computador.carga
    cargas_bruta.append(mayor_bruta)


    print("cantidad de tareas: ", n)
    print("cantidad de computadores: ", m)
    print("tiempo greedy: ", tiempos_greedy[-1])
    print("tiempo fuerza bruta: ", tiempos_fuerza_burta[-1])
    print("carga greedy: ", cargas_greedy[-1])
    print("cargas fuerza bruta: ", cargas_bruta[-1])

    print("----")

plt.figure()

plt.plot(cantidades, tiempos_greedy, marker="o", label="Greedy")
plt.plot(cantidades, tiempos_fuerza_burta, marker="o", label="Fuerza bruta")

plt.yscale("log")
plt.title("comparacion de tiempos de ejecucion")
plt.xlabel("cantidad de tareas")
plt.ylabel("tiempo en segundos (escala log)")
plt.legend()

plt.show()

plt.figure()

plt.plot(cantidades, cargas_greedy, marker="o", label="Greedy")
plt.plot(cantidades, cargas_bruta, marker="o", label="Fuerza Bruta")

plt.title("Comparacion de caldiad de soluciones")
plt.xlabel("Cantidad de tareas")
plt.ylabel("Tiempo total de finalizacion")

plt.legend()

plt.show()
