class Computador:
    def __init__(self, id):
        self.id = id
        self.tareas = []
        self.carga = 0

    def asignar_tarea(self, tarea):
        self.tareas.append(tarea)
        self.carga += tarea.duracion

    def quitar_tarea(self):
        tarea = self.tareas.pop()
        self.carga -= tarea.duracion

    def reiniciar(self):
        self.tareas = []
        self.carga = 0