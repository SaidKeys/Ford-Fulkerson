# Proyecto Ordinario 2026 — Ford-Fulkerson

**Universidad Modelo | Matemáticas Discretas | Equipo 02**

## 1. Descripción

Programa de escritorio desarrollado en Python para calcular el flujo máximo de una red dirigida mediante Ford-Fulkerson. Utiliza búsqueda en anchura (BFS) para seleccionar caminos aumentantes; esta variante se conoce como Edmonds-Karp.

El programa permite crear y modificar redes, visualizar las iteraciones en consola y en una ventana gráfica, comprobar el resultado mediante un corte mínimo, guardar entradas en JSON y exportar resultados en TXT. El algoritmo se implementa directamente mediante funciones, listas, matrices, condicionales y ciclos.

## 2. Requisitos

- Python 3 con soporte para Tcl/Tk (Tkinter).
- Windows y PowerShell para las instrucciones de esta guía. También puede utilizarse otro sistema compatible con Python y Tkinter.
- Visual Studio Code (opcional, para editar y ejecutar el código).
- No se necesitan paquetes externos de `pip`: `json`, `contextlib`, `math` y `tkinter` pertenecen a la biblioteca estándar de Python. Tkinter debe estar disponible en la instalación del intérprete.

Si Python no está instalado, puede obtenerse en <https://www.python.org/downloads/windows/>. Si se usa el instalador tradicional, habilitar la opción de agregar Python al PATH y el componente Tcl/Tk cuando estén disponibles.

## 3. Organización de los archivos

```text
FordFulkerson/
├── main.py          # Algoritmo, menú y manejo de archivos
├── visualizer.py    # Visualización de las redes mediante Tkinter
├── README.md        # Instrucciones de ejecución
├── data/            # Redes guardadas en JSON
│   ├── caso1.json
│   ├── caso2.json
│   ├── caso3.json
│   ├── caso4.json
│   └── caso5.json
└── results/         # Resultados exportados en TXT
    ├── caso1.txt
    ├── caso2.txt
    ├── caso3.txt
    ├── caso4.txt
    └── caso5.txt
```

Los archivos de ejemplo pueden generarse mediante el propio programa. Se pueden incluir casos adicionales. Es importante que los archivos Python tengan exactamente los nombres `main.py` y `visualizer.py`, y que las carpetas `data` y `results` estén en minúsculas y existan antes de guardar información.

## 4. Instrucciones de ejecución

1. Abrir la carpeta `FordFulkerson` en Visual Studio Code.
2. Abrir una terminal desde **Terminal > Nueva terminal**. La ubicación de trabajo debe ser la carpeta que contiene `main.py`.
3. Comprobar la instalación de Python:

   ```powershell
   python --version
   ```

4. Comprobar Tkinter:

   ```powershell
   python -m tkinter
   ```

   Si se abre una ventana de prueba, cerrarla y continuar. Si falla, revisar que el intérprete seleccionado incluya Tcl/Tk.

5. Crear las carpetas si todavía no existen:

   ```powershell
   New-Item -ItemType Directory -Force -Path data, results
   ```

6. Ejecutar el programa principal:

   ```powershell
   python main.py
   ```

Si Windows reconoce `py` en lugar de `python`, utilizar `py --version`, `py -m tkinter` y `py main.py`. Si ya existe un entorno virtual `.venv` con Python y Tkinter, también puede ejecutarse `.\.venv\Scripts\python.exe main.py`. En VS Code se puede seleccionar el intérprete con **Ctrl + Shift + P > Python: Select Interpreter**.

No ejecutar `visualizer.py` directamente: la ventana se abre desde la opción 10 del programa principal.

## 5. Menú principal

Al iniciar se carga automáticamente el caso de prueba 1. Después de cada operación, presionar Enter cuando se solicite para regresar al menú.

| Opción | Función |
| --- | --- |
| 1 | Cargar uno de los tres casos de prueba predefinidos. |
| 2 | Crear una red personalizada con nombres de nodos, arcos y capacidades; elegir fuente y sumidero. |
| 3 | Modificar, agregar o eliminar una conexión dirigida. Una capacidad de cero elimina la conexión. |
| 4 | Cambiar la fuente y el sumidero de la red actual. |
| 5 | Mostrar nodos, arcos, capacidades y matriz original. |
| 6 | Ejecutar Ford-Fulkerson y mostrar el procedimiento completo en consola. |
| 7 | Guardar la red actual en un archivo JSON. |
| 8 | Cargar una red guardada en JSON. |
| 9 | Ejecutar y exportar los resultados a un archivo TXT. |
| 10 | Ejecutar el algoritmo y abrir la interfaz gráfica para consultar sus estados. |
| 0 | Salir del programa. |

## 6. Casos de prueba

Para los casos 1 a 3, seleccionar la opción 1 y elegir el caso correspondiente. Para cargar cualquiera de los cinco archivos entregados, seleccionar la opción 8 e introducir `caso1`, `caso2`, `caso3`, `caso4` o `caso5`. Los casos 4 y 5 se cargan desde JSON, no desde el submenú de casos predefinidos. Después, utilizar la opción 6 para consultar el procedimiento o la opción 10 para abrir el visualizador.

| Caso | Descripción | Nodos | Arcos | Aumentos de flujo | Flujo máximo esperado | Corte mínimo esperado |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| 1 | Red sencilla con varias rutas | 4 | 5 | 5, 5, 2 | 12 | 12 |
| 2 | Red compleja con capacidades diferentes | 6 | 10 | 12, 4, 7 | 23 | 23 |
| 3 | Red del caso 1 con B → T modificado de 7 a 9 | 4 | 5 | 5, 5, 3 | 13 | 13 |
| 4 | Red personalizada A, E, I, O, U; fuente O y sumidero U | 5 | 5 | 4 | 4 | 4 |
| 5 | Red con uso de un arco residual inverso | 6 | 7 | 1, 1 | 2 | 2 |

Los cinco TXT de [results/](./results/) se regeneraron ejecutando el programa con sus respectivos JSON de [data/](./data/), mediante las opciones 8 y 9. Se verificaron los datos de entrada, caminos aumentantes, cuellos de botella, matrices residuales, flujo máximo y corte mínimo. Esta comprobación corresponde a ejecuciones en consola; no implica una nueva prueba visual de la interfaz gráfica.

El caso 5 utiliza los nodos S, A, B, C, D y T, en ese orden, y los arcos S → A, S → B, A → C, A → D, B → C, C → T y D → T, todos con capacidad 1. Con el orden de exploración BFS del programa, el primer camino es S → A → C → T y el segundo es S → B → C → A → D → T. El segundo recorre C → A, inverso residual de A → C, para cancelar el flujo anterior en ese arco y alcanzar un flujo total de 2.

### Comprobación del corte mínimo

- Caso 1: A → T (5) y B → T (7). Capacidad total: 12.
- Caso 2: V1 → V3 (12), V4 → V3 (7) y V4 → T (4). Capacidad total: 23.
- Caso 3: S → A (8) y S → B (5). Capacidad total: 13.
- Caso 4: O → U (4). Capacidad total: 4.
- Caso 5: S → A (1) y S → B (1). Capacidad total: 2.

En cada caso se cumple que el flujo máximo es igual a la capacidad del corte mínimo.

## 7. Crear y modificar una red

Para crear una red nueva, elegir la opción 2, ingresar la cantidad de nodos y sus nombres, indicar la cantidad de conexiones, seleccionar el origen y destino de cada arco e introducir su capacidad. Finalmente, elegir la fuente y el sumidero.

Para demostrar la modificación de una red sin cambiar el código:

1. Cargar el caso 1 mediante la opción 1.
2. Ejecutar la opción 6 y comprobar el flujo máximo de 12.
3. Regresar al menú y seleccionar la opción 3.
4. Elegir B como origen (número 3) y T como destino (número 4).
5. Introducir 9 como nueva capacidad en lugar de 7.
6. Ejecutar nuevamente la opción 6 o la opción 10.
7. Comprobar que el flujo máximo y el corte mínimo ahora son 13.

El resultado cambia porque la capacidad total de salida de S es 8 + 5 = 13. No es necesario editar el código del algoritmo.

## 8. Interfaz gráfica

Seleccionar la opción 10. La ventana muestra los nodos, las flechas dirigidas, las capacidades y los estados registrados durante la ejecución.

| Control | Función |
| --- | --- |
| Inicio | Regresar al estado inicial. |
| Anterior | Retroceder un estado. |
| Siguiente | Avanzar un estado. |
| Resultado final | Mostrar el flujo máximo y el corte mínimo. |
| Red original | Mostrar las etiquetas en formato flujo/capacidad. |
| Red residual | Mostrar las capacidades residuales disponibles. |

El nodo fuente es verde, el sumidero rojo y los nodos intermedios azules. Los caminos aumentantes se resaltan en verde; los arcos residuales que no existían en ese sentido en la red original se muestran en morado; los arcos del corte mínimo se resaltan en naranja en la vista original final. Los valores residuales de cada iteración corresponden al estado posterior al aumento.

Cerrar la ventana para regresar a la consola y presionar Enter cuando se solicite.

## 9. Guardar y cargar redes JSON

- Opción 7: escribir un nombre de archivo, por ejemplo `caso1`. El programa agrega `.json` si hace falta y guarda la red en `data/caso1.json`.
- Opción 8: escribir el nombre del archivo previamente guardado para recuperar la red y sus terminales.

Ejemplo del formato del caso 1:

```json
{
    "nodes": ["S", "A", "B", "T"],
    "capacity": [
        [0, 8, 5, 0],
        [0, 0, 3, 5],
        [0, 0, 0, 7],
        [0, 0, 0, 0]
    ],
    "source": 0,
    "sink": 3
}
```

Los índices empiezan en cero: `source: 0` identifica S y `sink: 3` identifica T. Cada posición `capacity[u][v]` representa la capacidad del arco dirigido del nodo `u` al nodo `v`. El cero representa ausencia de capacidad. Utilizar nombres de archivo simples, sin rutas ni separadores de carpeta.

**Importante:** guardar con el mismo nombre de un JSON existente sobrescribe su contenido. La carga valida los datos antes de sustituir la red actual.

## 10. Exportar resultados TXT

Seleccionar la opción 9 y escribir un nombre, por ejemplo `caso1`. Se genera `results/caso1.txt` con los datos de entrada, caminos aumentantes, cuellos de botella, cambios en la red residual, matrices, flujo acumulado, flujo máximo y corte mínimo.

El programa ejecuta nuevamente el algoritmo al exportar y muestra el archivo generado en consola. No sobrescribe archivos TXT existentes; utilizar otro nombre si ya existe uno con ese nombre.

## 11. Implementación y funciones principales

En `main.py`, `bfs()` identifica caminos con capacidad residual positiva; `ford_fulkerson()` calcula los cuellos de botella, actualiza capacidades y acumula el flujo; `min_cut()` identifica los arcos entre nodos alcanzables y no alcanzables desde la fuente; `record_step()` guarda los estados para la interfaz. `create_network()`, `modify_capacity()` y `select_terminals()` gestionan los datos de entrada. `save_network()`, `load_network()` y `export_results()` manejan los archivos.

En `visualizer.py`, `show_visualizer()` recibe los datos de ejecución y dibuja los grafos mediante Tkinter. No vuelve a implementar el algoritmo matemático.

## 12. Validaciones y limitaciones

- Redes de 2 a 20 nodos, con nombres no vacíos y sin duplicados exactos.
- Capacidades enteras de 0 a 1,000,000. No se admiten capacidades negativas ni decimales.
- Fuente y sumidero deben ser distintos. No se permiten lazos ni arcos paralelos del mismo origen al mismo destino; sí se admiten arcos en sentidos opuestos.
- Las matrices residuales se copian para que una ejecución no altere las capacidades originales.
- En arcos originales en ambos sentidos, la matriz residual combina capacidad disponible y posibilidad de cancelar flujo. La etiqueta de flujo representa una solución neta sin flujos simultáneos opuestos.
- En redes densas pueden cruzarse flechas o superponerse etiquetas; la consola y las matrices permiten consultar los valores con precisión.
- Las rutas de almacenamiento son relativas a la carpeta de trabajo. Ejecutar desde la raíz del proyecto.

## 13. Solución de problemas

| Problema | Solución |
| --- | --- |
| `Python was not found` | Probar `py --version` o instalar/configurar Python. |
| No se abre la ventana de Tkinter | Ejecutar `python -m tkinter` y comprobar que el intérprete incluye Tcl/Tk. |
| Error al importar `show_visualizer` | Verificar que `visualizer.py` esté junto a `main.py`, que contenga la función `show_visualizer` y que esté guardado. |
| No se puede guardar o exportar | Verificar la carpeta de trabajo y la existencia de `data` y `results`. |
| El TXT ya existe | Elegir otro nombre para conservar la evidencia anterior. |

## 14. Referencias de uso

- Guía del Proyecto Ordinario 2026, Matemáticas Discretas, Universidad Modelo.
- Documentación de Python: <https://docs.python.org/3/>
- Tkinter: <https://docs.python.org/3/library/tkinter.html>
- JSON: <https://docs.python.org/3/library/json.html>

---
Proyecto académico — Equipo 02, 2026.
