from computador import Computador

class Planificador:
    def __init__(self, tareas, cantidad_de_computadores):
        if cantidad_de_computadores <= 0:
            raise ValueError("Debe haber almenos un computador")
        self.tareas = tareas
        self.cantidad_computadores = cantidad_de_computadores

    def greedy(self):
        computadores = []
        cargas = []

        for i in range(self.cantidad_computadores):
            computadores.append(Computador(i+1))
            cargas.append(0)

        for tarea in self.tareas:
            menor = 0

            for i in range(len(cargas)):
                if cargas[i]<cargas[menor]:
                    menor = i

            computadores[menor].asignar_tarea(tarea)
            cargas[menor] += tarea.duracion
        return computadores

    def exhaustivo(self):
        Computadores = []
        return Computadores