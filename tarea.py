class Tarea:
    def __init__(self, id, duracion):
        if duracion <= 0:
            raise ValueError("La duración debe ser positiva")

        self.id = id
        self.duracion = duracion

def agregar_tarea(tareas, tarea):
    i=0

    while i < len(tareas):
        if tarea.duracion > tareas[i].duracion:
            break
        i+=1

    tareas.insert(i, tarea)