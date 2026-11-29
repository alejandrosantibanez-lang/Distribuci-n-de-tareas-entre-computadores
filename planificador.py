from computador import Computador
import itertools


class Planificador:
    def __init__(self, tareas, cantidad_de_computadores):
        if cantidad_de_computadores <= 0:
            raise ValueError("Debe haber al menos un computador.")
        self.tareas = tareas
        self.cantidad_computadores = cantidad_de_computadores
        self.computadores = [Computador(i + 1) for i in range(cantidad_de_computadores)]

    def reiniciar_computadores(self):
        for pc in self.computadores:
            pc.reiniciar()

    def greedy(self):
        self.reiniciar_computadores()

        for tarea in self.tareas:
            menor = 0
            for i in range(1, self.cantidad_computadores):
                if self.computadores[i].carga < self.computadores[menor].carga:
                    menor = i

            self.computadores[menor].asignar_tarea(tarea)

        return self.computadores


    def resolver_fuerza_bruta(self):
        self.reiniciar_computadores()
        num_pcs = self.cantidad_computadores
        num_tareas = len(self.tareas)

        mejor_tiempo = float('inf')
        mejor_combinacion = None

        for combinacion in itertools.product(range(num_pcs), repeat=num_tareas):
            cargas = [0] * num_pcs
            for indice_tarea, indice_pc in enumerate(combinacion):
                cargas[indice_pc] += self.tareas[indice_tarea].duracion

            tiempo_actual = max(cargas)
            if tiempo_actual < mejor_tiempo:
                mejor_tiempo = tiempo_actual
                mejor_combinacion = combinacion

        if mejor_combinacion is not None:
            for indice_tarea, indice_pc in enumerate(mejor_combinacion):
                self.computadores[indice_pc].asignar_tarea(self.tareas[indice_tarea])

        return self.computadores

    def obtener_tiempo_total(self):
        return max(pc.carga for pc in self.computadores)
