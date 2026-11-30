#python -m unittest test_planificador.py -v

import unittest

from tarea import Tarea, agregar_tarea
from planificador import Planificador

class TestPlanificador(unittest.TestCase):

    def test_greedy(self):

        tareas = []

        agregar_tarea(tareas, Tarea(1,8))
        agregar_tarea(tareas, Tarea(2,6))
        agregar_tarea(tareas, Tarea(3,4))
        agregar_tarea(tareas, Tarea(4,3))

        planificador = Planificador(tareas, 2)

        computadores = planificador.greedy()

        self.assertEqual(computadores[0].carga, 11)

        self.assertEqual(computadores[1].carga, 10)

        # Verifica que estén todas las tareas sin pérdidas ni duplicados
        total_tareas = sum(len(pc.tareas) for pc in computadores)
        self.assertEqual(total_tareas, 4)

    def test_un_computador(self):
        tareas = [Tarea(1,5), Tarea(2,3)]

        planificador = Planificador(tareas, 1)

        computadores = planificador.greedy()

        self.assertEqual(computadores[0].carga, 8)

    def test_sin_tareas(self):

        tareas = []
        planificador = Planificador(tareas, 2)
        computadores = planificador.greedy()

        self.assertEqual(computadores[0].carga, 0)
        self.assertEqual(computadores[1].carga, 0)

    def test_unatarea(self):
        tareas = [Tarea(1,5)]
        planificador = Planificador(tareas, 2)
        computadores = planificador.greedy()

        self.assertEqual(computadores[0].carga, 5)
        self.assertEqual(computadores[1].carga, 0)

    def test_mas_computadores(self):
        tareas = [Tarea(1,8), Tarea(2,5)]
        planificador = Planificador(tareas, 4)
        computadores = planificador.greedy()

        self.assertEqual(computadores[0].carga, 8)
        self.assertEqual(computadores[1].carga, 5)
        self.assertEqual(computadores[2].carga, 0)
        self.assertEqual(computadores[3].carga, 0)

        #------------------------
        #test de fuerza bruta ahora
        #-------------------------

    def test_fuerza_bruta(self):

        tareas = []

        agregar_tarea(tareas, Tarea(1,8))
        agregar_tarea(tareas, Tarea(2,6))
        agregar_tarea(tareas, Tarea(3,4))
        agregar_tarea(tareas, Tarea(4,2))

        planificador = Planificador(tareas, 2)

        computadores = planificador.resolver_fuerza_bruta()

        self.assertEqual(computadores[0].carga, 10)

        self.assertEqual(computadores[1].carga, 10)

        # Verifica que estén todas las tareas sin pérdidas ni duplicados
        total_tareas = sum(len(pc.tareas) for pc in computadores)
        self.assertEqual(total_tareas, 4)

    def test_un_computador_bruta(self):
        tareas = [Tarea(1,5), Tarea(2,3)]

        planificador = Planificador(tareas, 1)

        computadores = planificador.resolver_fuerza_bruta()

        self.assertEqual(computadores[0].carga, 8)

    def test_sin_tareas_bruta(self):

        tareas = []
        planificador = Planificador(tareas, 2)
        computadores = planificador.resolver_fuerza_bruta()

        self.assertEqual(computadores[0].carga, 0)
        self.assertEqual(computadores[1].carga, 0)

    def test_unatarea_bruta(self):
        tareas = [Tarea(1,5)]
        planificador = Planificador(tareas, 2)
        computadores = planificador.resolver_fuerza_bruta()

        self.assertEqual(computadores[0].carga, 5)
        self.assertEqual(computadores[1].carga, 0)
        
    def test_mas_computadores_bruta(self):
        tareas = [Tarea(1, 8), Tarea(2, 5)]
        planificador = Planificador(tareas, 4)
        computadores = planificador.resolver_fuerza_bruta()

        # En fuerza bruta el orden de qué PC recibe la tarea puede variar según la primera
        # combinación óptima encontrada, así que ordenamos las cargas para verificar
        cargas_ordenadas = sorted([pc.carga for pc in computadores], reverse=True)
        self.assertEqual(cargas_ordenadas, [8, 5, 0, 0])


        #------------------------
        #test de greedy no optimo
        #-------------------------


    def test_comparacion(self):
        tareas = [
            Tarea(1, 3),
            Tarea(2, 3),
            Tarea(3, 2),
            Tarea(4, 2),
            Tarea(5, 2)
        ]
        planificador = Planificador(tareas, 2)

        planificador.greedy()
        tiempo_greedy = planificador.obtener_tiempo_total()

        planificador.resolver_fuerza_bruta()
        tiempo_fuerza_bruta = planificador.obtener_tiempo_total()

        self.assertEqual(tiempo_greedy, 7)
        self.assertEqual(tiempo_fuerza_bruta, 6)

        #------------------------
        #test excepciones
        #-------------------------

    def test_duracion_negativa(self):
        with self.assertRaises(ValueError):
            Tarea(1, -5)

    def test_duracion_cero(self):
        with self.assertRaises(ValueError):
            Tarea(1, 0)

    def test_cero_computadores(self):
        tareas = [Tarea(1,5)]
        with self.assertRaises(ValueError):
            Planificador(tareas, 0)



if __name__ == "__main__":
    unittest.main()
    