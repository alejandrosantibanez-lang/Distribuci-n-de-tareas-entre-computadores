# Distribución de tareas entre computadores

Proyecto final de Programación II — Segundo semestre 2026.

## Descripción

El programa distribuye tareas de distintas duraciones entre computadores idénticos, buscando minimizar el tiempo de finalización de la última tarea. Se implementan dos algoritmos: Greedy y búsqueda exhaustiva (fuerza bruta).

El programa cuenta con una interfaz gráfica desarrollada con PyQt6, gráficos generados con Matplotlib, pruebas unitarias y experimentos comparativos.

## 1. Requisitos

- Python 3 instalado.
- PyQt6.
- Matplotlib.

Las bibliotecas `itertools`, `random`, `time` y `unittest` están incluidas en Python y no requieren instalación adicional.

## 2. Instalación

Abrir la carpeta del proyecto en Visual Studio Code o en una terminal.

Verificar que Python esté instalado:

```bash
python --version
```

Instalar las dependencias:

```bash
python -m pip install PyQt6 matplotlib
```

## 3. Ejecutar el programa

Desde la carpeta principal del proyecto, ejecutar:

```bash
python main.py
```

En la interfaz gráfica:

1. Seleccionar la cantidad de computadores.
2. Ingresar la duración de una tarea y presionar el botón para agregarla.
3. Repetir el paso anterior para ingresar todas las tareas.
4. Seleccionar Greedy o fuerza bruta.
5. Revisar la distribución, la carga de cada computador, el tiempo total de finalización, el tiempo de ejecución y el gráfico generado.
6. Utilizar el botón para limpiar las tareas si se desea realizar una nueva prueba.

## 4. Ejecutar las pruebas unitarias

```bash
python -m unittest test_planificador.py -v
```

Las pruebas comprueban el funcionamiento de ambos algoritmos, incluyendo casos normales, casos límite y datos inválidos.

## 5. Ejecutar los experimentos comparativos

```bash
python experimentos.py
```

Los experimentos comparan ambos algoritmos utilizando las mismas instancias de tareas y distintos tamaños de entrada. Se analiza el tiempo de ejecución y la calidad de las distribuciones obtenidas.

Se generan dos gráficos:

- `rendimiento.png`: comparación de los tiempos de ejecución.
- `calidad.png`: comparación de los tiempos totales de finalización.

## 6. Estructura del proyecto

```text
Proyecto/
├── main.py                 # Inicio del programa
├── interfaz.py             # Interfaz gráfica
├── tarea.py                # Clase Tarea e inserción ordenada
├── computador.py           # Clase Computador
├── planificador.py         # Algoritmos de distribución
├── graficos.py             # Gráficos de distribución
├── experimentos.py         # Experimentos comparativos
├── test_planificador.py    # Pruebas unitarias
└── README.md               # Instrucciones de ejecución
```

## 7. Consideraciones

- Las duraciones de las tareas y la cantidad de computadores deben ser positivas.
- Greedy es rápido, pero no garantiza una solución óptima.
- Fuerza bruta encuentra una solución óptima al completar la búsqueda, pero su costo aumenta considerablemente al incrementar la cantidad de tareas o computadores. Se recomienda utilizar instancias pequeñas para este algoritmo.
