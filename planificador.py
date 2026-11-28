from computador import Computador
import itertools

class Planificador:
    def __init__(self, tareas, cantidad_de_computadores):
        if cantidad_de_computadores <= 0:
            raise ValueError("Debe haber almenos un computador")
        self.tareas = tareas
        self.cantidad_computadores = cantidad_de_computadores
        self.computadores = []

        for i in range(cantidad_de_computadores):
            self.computadores.append(Computador(i + 1))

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


    def resolver_fuerza_bruta(self):
        num_pcs = len(self.computadores)
        num_tareas = len(self.tareas)

        mejor_tiempo = float('inf')
        mejor_combinacion = None

        # Genera todas las combinaciones posibles de índices de PCs
        # Ej: para 2 PCs y 3 tareas genera (0,0,0), (0,0,1), (0,1,0), etc.
        for combinacion in itertools.product(range(num_pcs), repeat=num_tareas):

            # 1. Calcular cuánto tiempo acumula cada PC en esta combinación
            cargas = [0] * num_pcs
            for indice_tarea, indice_pc in enumerate(combinacion):
                cargas[indice_pc] += self.tareas[indice_tarea].duracion

            # 2. Ver cuál PC terminó más tarde (el makespan de esta opción)
            tiempo_actual = max(cargas)

            # 3. Si mejora nuestro récord, guardamos la combinación ganadora
            if tiempo_actual < mejor_tiempo:
                mejor_tiempo = tiempo_actual
                mejor_combinacion = combinacion

        # 4. Al terminar, cargamos la combinación ganadora en los objetos Computador reales
        for pc in self.computadores:
            pc.reiniciar()

        if mejor_combinacion is not None:
            for indice_tarea, indice_pc in enumerate(mejor_combinacion):
                self.computadores[indice_pc].asignar_tarea(self.tareas[indice_tarea])

        return self.cantidad_computadores