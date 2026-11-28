import matplotlib.pyplot as plt

def graficar(computadores, algoritmo):

    for computador in computadores:
        inicio = 0

        for tarea in computador.tareas:
            plt.barh( computador.id, tarea.duracion, left = inicio)

            plt.text(inicio + tarea.duracion / 2, computador.id, "T" + str(tarea.id), ha="center", va="center")

            inicio += tarea.duracion

    plt.title("distribucion de tareas - " + algoritmo)

    plt.xlabel("tiempo en segundos")

    plt.ylabel("computadores")

    plt.yticks(range(1, len(computadores)+1))

    plt.show()