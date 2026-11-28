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

        computadores = planificador.greedy(computadores[0].carga, 11)

        self.assertEqual()