import json
from contextlib import redirect_stdout
from visualizer import show_visualizer

# Mostrar la red original
def show_graph(capacity, nodes):

    print("\n--- RED ORIGINAL ---")

    n = len(nodes)

    for u in range(n):
        for v in range(n):
            if capacity[u][v] > 0:
                print(nodes[u], "->", nodes[v],
                      "| Capacidad:", capacity[u][v])


# Buscar caminos aumentantes mediante BFS
def bfs(residual, source):

    n = len(residual)

    parent = [-1] * n
    queue = [source]

    parent[source] = source

    index = 0

    while index < len(queue):

        u = queue[index]
        index += 1

        for v in range(n):

            if parent[v] == -1 and residual[u][v] > 0:

                parent[v] = u
                queue.append(v)

    return parent


# Mostrar la matriz residual
def show_residual(residual, nodes):

    print("\n--- MATRIZ RESIDUAL ---")

    print(" ", end=" ")

    for node in nodes:
        print(node, end="\t")

    print()

    for i in range(len(nodes)):

        print(nodes[i], end="\t")

        for j in range(len(nodes)):
            print(residual[i][j], end="\t")

        print()


# Calcular el corte minimo
def min_cut(capacity, parent, nodes):

    n = len(nodes)
    cut_capacity = 0

    print("\n--- CORTE MINIMO ---")

    print("Nodos alcanzables:")

    for u in range(n):
        if parent[u] != -1:
            print(nodes[u], end=" ")

    print("\nNodos no alcanzables:")

    for v in range(n):
        if parent[v] == -1:
            print(nodes[v], end=" ")

    print("\n\nArcos del corte minimo:")

    for u in range(n):
        for v in range(n):

            if parent[u] != -1 and parent[v] == -1:

                if capacity[u][v] > 0:

                    print(nodes[u], "->", nodes[v],
                          "| Capacidad:", capacity[u][v])

                    cut_capacity += capacity[u][v]

    return cut_capacity

# Registrar los datos de cada iteracion
def record_step(steps, residual, path, bottleneck,
                max_flow, reachable=None):

    if steps == None:
        return

    matrix_copy = []

    for i in range(len(residual)):

        row = []

        for j in range(len(residual)):
            row.append(residual[i][j])

        matrix_copy.append(row)

    step = {
        "residual": matrix_copy,
        "path": path[:],
        "bottleneck": bottleneck,
        "max_flow": max_flow,
        "reachable": reachable
    }

    steps.append(step)

# Algoritmo Ford-Fulkerson
def ford_fulkerson(capacity, source, sink, nodes, steps=None):

    n = len(nodes)

    residual = []

    # Copiar la matriz original
    for i in range(n):

        row = []

        for j in range(n):
            row.append(capacity[i][j])

        residual.append(row)

    max_flow = 0
    iteration = 1

    record_step(steps, residual, [], 0, max_flow)

    while True:

        parent = bfs(residual, source)

        # Si no existe otro camino, termina el ciclo
        if parent[sink] == -1:
            break

        # Calcular el cuello de botella
        v = sink
        bottleneck = residual[parent[v]][v]

        path = [sink]

        while v != source:

            u = parent[v]

            if residual[u][v] < bottleneck:
                bottleneck = residual[u][v]

            path.append(u)
            v = u

        path.reverse()

        print("\n--- ITERACION", iteration, "---")

        print("Camino aumentante:", end=" ")

        for i in range(len(path)):

            print(nodes[path[i]], end="")

            if i < len(path) - 1:
                print(" -> ", end="")

        print("\nCuello de botella:", bottleneck)

        print("\nCambios en capacidades residuales:")

        # Actualizar la red residual
        for i in range(len(path) - 1):

            u = path[i]
            v = path[i + 1]

            # Capacidad residual anterior
            old_forward = residual[u][v]
            old_reverse = residual[v][u]

            # Arco directo
            residual[u][v] -= bottleneck

            # Arco inverso
            residual[v][u] += bottleneck

            print(nodes[u], "->", nodes[v], ":",
                  old_forward, "->", residual[u][v])

            print(nodes[v], "->", nodes[u], "(inverso):",
                  old_reverse, "->", residual[v][u])

        max_flow += bottleneck

        print("\nFlujo acumulado:", max_flow)

        show_residual(residual, nodes)

        record_step(
            steps, residual, path,
            bottleneck, max_flow
        )
        iteration += 1

    print("\nNo existen mas caminos aumentantes.")

    print("\n--- RESULTADO FINAL ---")
    print("Flujo maximo:", max_flow)

    # Mostrar el flujo final de los arcos originales
    print("\nFlujo / capacidad:")

    for u in range(n):
        for v in range(n):

            if capacity[u][v] > 0:

                flow = capacity[u][v] - residual[u][v]

                if flow < 0:
                    flow = 0

                print(nodes[u], "->", nodes[v],
                      ":", flow, "/", capacity[u][v])

    # Calcular el corte minimo
    cut_capacity = min_cut(capacity, parent, nodes)

    print("\nCapacidad del corte minimo:", cut_capacity)

    
    # Comprobar el resultado
    if max_flow == cut_capacity:

        print("Verificacion correcta.")
        print("Flujo maximo = Corte minimo")

    else:

        print("Error en la verificacion.")

    # Registrar el estado final del algoritmo
    record_step(
        steps, residual, [], 0,
        max_flow, parent[:]
    )

    return max_flow

# Leer y validar numeros enteros
def read_integer(message, minimum, maximum):

    while True:

        try:
            number = int(input(message))

            if number >= minimum and number <= maximum:
                return number

            print("Ingrese un numero entre",
                  minimum, "y", maximum)

        except ValueError:
            print("Debe ingresar un numero entero.")

# Seleccionar un nodo
def select_node(nodes, message):

    print()

    for i in range(len(nodes)):
        print(i + 1, ".", nodes[i])

    option = read_integer(message, 1, len(nodes))

    return option - 1

# Seleccionar fuente y sumidero
def select_terminals(nodes):

    source = select_node(nodes, "Seleccione la fuente: ")

    while True:

        sink = select_node(nodes, "Seleccione el sumidero: ")

        if source != sink:
            break

        print("La fuente y el sumidero deben ser diferentes.")

    return source, sink

# Crear una red personalizada
def create_network():

    print("\n--- CREAR RED PERSONALIZADA ---")

    n = read_integer("Cantidad de nodos: ", 2, 20)

    nodes = []
    capacity = []

    # Registrar los nombres de los nodos
    for i in range(n):

        while True:

            name = input("Nombre del nodo: ").strip().upper()

            if name == "":
                print("El nombre no puede estar vacio.")

            elif name in nodes:
                print("Ese nodo ya existe.")

            else:
                nodes.append(name)
                break

    # Crear la matriz de capacidades
    for i in range(n):

        row = []

        for j in range(n):
            row.append(0)

        capacity.append(row)

    # Cantidad de conexiones
    max_edges = n * (n - 1)

    edges = read_integer(
        "Cantidad de conexiones: ", 0, max_edges
    )

    # Registrar los arcos dirigidos
    for i in range(edges):

        print("\nConexion", i + 1)

        while True:

            u = select_node(nodes, "Nodo de origen: ")
            v = select_node(nodes, "Nodo de destino: ")

            if u == v:
                print("Los nodos deben ser diferentes.")

            elif capacity[u][v] > 0:
                print("Esta conexion ya existe.")

            else:
                break

        value = read_integer(
            "Capacidad de la conexion: ", 1, 1000000
        )

        capacity[u][v] = value

    print("\nRed creada correctamente.")

    return nodes, capacity


# Modificar, agregar o eliminar una conexion
def modify_capacity(capacity, nodes):

    print("\n--- MODIFICAR CONEXIONES ---")

    u = select_node(nodes, "Nodo de origen: ")

    v = select_node(nodes, "Nodo de destino: ")

    if u == v:

        print("Los nodos deben ser diferentes.")
        return

    old_capacity = capacity[u][v]

    print("\nConexion seleccionada:",
          nodes[u], "->", nodes[v])

    print("Capacidad actual:", old_capacity)

    print("Ingrese 0 para eliminar la conexion.")

    new_capacity = read_integer(
        "Nueva capacidad: ", 0, 1000000
    )

    capacity[u][v] = new_capacity

    if new_capacity == 0:

        print("La conexion no tiene capacidad.")

    elif old_capacity == 0:

        print("Nueva conexion agregada.")

    else:

        print("Capacidad modificada correctamente.")

    print("Capacidad anterior:", old_capacity)
    print("Capacidad nueva:", new_capacity)


# Cargar los casos de prueba
def load_test_case(option):

    # Caso 2: red compleja
    if option == 2:

        nodes = ["S", "V1", "V2", "V3", "V4", "T"]

        capacity = [
            [0, 16, 13, 0, 0, 0],
            [0, 0, 10, 12, 0, 0],
            [0, 4, 0, 0, 14, 0],
            [0, 0, 9, 0, 0, 20],
            [0, 0, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0]
        ]

    # Caso 1 y caso 3
    else:

        nodes = ["S", "A", "B", "T"]

        capacity = [
            [0, 8, 5, 0],
            [0, 0, 3, 5],
            [0, 0, 0, 7],
            [0, 0, 0, 0]
        ]

        if option == 3:
            capacity[2][3] = 9

    return nodes, capacity


# Mostrar informacion de la red
def show_network(capacity, nodes, source, sink):

    print("\n--- INFORMACION DE LA RED ---")

    print("Cantidad de nodos:", len(nodes))

    print("Fuente:", nodes[source])
    print("Sumidero:", nodes[sink])

    print("\nNodos:")

    for i in range(len(nodes)):
        print(i + 1, ".", nodes[i])

    # Mostrar las conexiones originales
    show_graph(capacity, nodes)

    # Mostrar la matriz de capacidades
    print("\n--- MATRIZ DE CAPACIDADES ---")

    print("\t", end="")

    for node in nodes:
        print(node, end="\t")

    print()

    for i in range(len(nodes)):

        print(nodes[i], end="\t")

        for j in range(len(nodes)):
            print(capacity[i][j], end="\t")

        print()


# Guardar una red en un archivo JSON
def save_network(nodes, capacity, source, sink):

    print("\n--- GUARDAR RED ---")

    filename = input("Nombre del archivo: ").strip()

    if filename == "":
        print("El nombre no puede estar vacio.")
        return

    if not filename.endswith(".json"):
        filename += ".json"

    path = "data/" + filename

    # Agrupar los datos de la red
    data = {
        "nodes": nodes,
        "capacity": capacity,
        "source": source,
        "sink": sink
    }

    try:

        with open(path, "w", encoding="utf-8") as file:

            json.dump(data, file, indent=4)

        print("\nRed guardada correctamente.")
        print("Archivo:", path)

    except OSError:

        print("No se pudo guardar el archivo.")


# Validar los datos de una red
def validate_network(nodes, capacity, source, sink):

    # Comprobar los tipos de datos
    if type(nodes) != list or type(capacity) != list:
        return False

    n = len(nodes)

    # Comprobar la cantidad de nodos
    if n < 2 or n > 20:
        return False

    # Validar nombres y evitar duplicados
    for i in range(n):

        if type(nodes[i]) != str:
            return False

        if nodes[i].strip() == "":
            return False

        for j in range(i + 1, n):

            if nodes[i] == nodes[j]:
                return False

    # Comprobar el tamaño de la matriz
    if len(capacity) != n:
        return False

    for i in range(n):

        if type(capacity[i]) != list:
            return False

        if len(capacity[i]) != n:
            return False

        for j in range(n):

            # Validar las capacidades
            if type(capacity[i][j]) != int:
                return False

            if capacity[i][j] < 0:
                return False

            if capacity[i][j] > 1000000:
                return False

            # Evitar conexiones al mismo nodo
            if i == j and capacity[i][j] != 0:
                return False

    # Validar fuente y sumidero
    if type(source) != int or type(sink) != int:
        return False

    if source < 0 or source >= n:
        return False

    if sink < 0 or sink >= n:
        return False

    if source == sink:
        return False

    return True

# Cargar una red desde un archivo JSON
def load_network():

    print("\n--- CARGAR RED ---")

    filename = input("Nombre del archivo: ").strip()

    if filename == "":
        print("El nombre no puede estar vacio.")
        return None

    if not filename.endswith(".json"):
        filename += ".json"

    path = "data/" + filename

    try:

        with open(path, "r", encoding="utf-8") as file:

            data = json.load(file)

        nodes = data["nodes"]
        capacity = data["capacity"]
        source = data["source"]
        sink = data["sink"]

        # Comprobar que la red sea valida
        if not validate_network(
            nodes, capacity, source, sink
        ):

            print("El archivo contiene una red no valida.")
            return None

        print("\nRed cargada correctamente.")
        print("Archivo:", path)

        return nodes, capacity, source, sink

    except FileNotFoundError:

        print("El archivo no existe.")

    except json.JSONDecodeError:

        print("El archivo JSON tiene un formato incorrecto.")

    except (KeyError, TypeError):

        print("El archivo no contiene los datos requeridos.")

    except OSError:

        print("No se pudo abrir el archivo.")

    return None

# Exportar resultados del algoritmo a un archivo TXT
def export_results(nodes, capacity, source, sink):

    print("\n--- EXPORTAR RESULTADOS ---")

    filename = input("Nombre del archivo: ").strip()

    if filename == "":
        print("El nombre no puede estar vacio.")
        return

    if "/" in filename or "\\" in filename:
        print("Ingrese solamente el nombre del archivo.")
        return

    if not filename.endswith(".txt"):
        filename += ".txt"

    path = "results/" + filename

    try:

        # Crear el archivo de resultados
        with open(path, "x", encoding="utf-8") as file:

            # Redirigir los mensajes al archivo TXT
            with redirect_stdout(file):

                print("====================================")
                print("       UNIVERSIDAD MODELO")
                print("       MATEMATICAS DISCRETAS")
                print("       PROYECTO ORDINARIO")
                print("             EQUIPO 02")
                print("====================================")

                print("\nALGORITMO FORD-FULKERSON")

                # Mostrar los datos de entrada
                show_network(
                    capacity, nodes, source, sink
                )

                # Ejecutar el algoritmo
                ford_fulkerson(
                    capacity, source, sink, nodes
                )

                print("\n--- FIN DEL REPORTE ---")

        print("\nResultados guardados correctamente.")
        print("Archivo:", path)

        # Leer y mostrar los resultados en consola
        with open(path, "r", encoding="utf-8") as file:

            content = file.read()

            print("\n", content)

    except FileExistsError:

        print("Ya existe un archivo con ese nombre.")
        print("Utilice otro nombre para guardar los resultados.")

    except OSError:

        print("No se pudo generar o leer el archivo.")
        print("Compruebe que exista la carpeta results.")

# Funcion principal
def main():

    # Cargar el primer caso al iniciar
    nodes, capacity = load_test_case(1)

    source = 0
    sink = len(nodes) - 1

    network_name = "Caso de prueba 1"

    while True:

        print("\n====================================")
        print("      PROYECTO FORD-FULKERSON")
        print("             EQUIPO 2")
        print("====================================")

        print("\nRed actual:", network_name)
        print("Fuente:", nodes[source])
        print("Sumidero:", nodes[sink])

        print("\n1. Cargar caso de prueba")
        print("2. Crear una red personalizada")
        print("3. Modificar o agregar conexiones")
        print("4. Cambiar fuente y sumidero")
        print("5. Mostrar red actual")
        print("6. Ejecutar Ford-Fulkerson")
        print("7. Guardar red en JSON")
        print("8. Cargar red desde JSON")
        print("9. Exportar resultados a TXT")
        print("10. Visualizar grafo")
        print("0. Salir")

        option = read_integer(
            "\nSeleccione una opcion: ", 0, 10
        )

        # Cargar caso de prueba
        if option == 1:

            print("\n1. Red sencilla")
            print("2. Red compleja")
            print("3. Capacidad modificada")

            test = read_integer(
                "Seleccione un caso: ", 1, 3
            )

            nodes, capacity = load_test_case(test)

            source = 0
            sink = len(nodes) - 1

            network_name = "Caso de prueba " + str(test)

            print("Caso cargado correctamente.")

        # Crear una red
        elif option == 2:

            nodes, capacity = create_network()

            source, sink = select_terminals(nodes)

            network_name = "Red personalizada"

        # Modificar conexiones
        elif option == 3:

            modify_capacity(capacity, nodes)

        # Cambiar fuente y sumidero
        elif option == 4:

            source, sink = select_terminals(nodes)

        # Mostrar la red
        elif option == 5:

            show_network(
                capacity, nodes, source, sink
            )

        # Ejecutar el algoritmo
        elif option == 6:

            show_network(
                capacity, nodes, source, sink
            )

            ford_fulkerson(
                capacity, source, sink, nodes
            )
            
        # Guardar la red actual
        elif option == 7:

            save_network(
                nodes, capacity, source, sink
            )

        # Cargar una red desde JSON
        elif option == 8:

            loaded_network = load_network()

            if loaded_network != None:

                nodes, capacity, source, sink = loaded_network

                network_name = "Red cargada desde JSON"
        
        # Exportar resultados a TXT
        elif option == 9:

            export_results(
                nodes, capacity, source, sink
            )

        # Visualizar el algoritmo
        elif option == 10:

            steps = []

            ford_fulkerson(
                capacity, source, sink, nodes, steps
            )

            show_visualizer(
                nodes, capacity, source, sink, steps
            )

        # Salir del programa
        elif option == 0:

            print("\nPrograma finalizado.")
            break

        input("\nPresione Enter para continuar...")

# Ejecutar el programa
main()
