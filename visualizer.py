import tkinter as tk
import math

# Crear la ventana de visualizacion
def show_visualizer(nodes, capacity, source, sink, steps):

    window = tk.Tk()

    window.title("Ford-Fulkerson | Equipo 02")
    window.geometry("1000x780")
    window.configure(bg="#F1F5F9")

    current_step = 0
    mode = "original"

    # Titulo principal
    title = tk.Label(
        window,
        text="Algoritmo Ford-Fulkerson",
        font=("Arial", 22, "bold"),
        bg="#F1F5F9",
        fg="#1E293B"
    )

    title.pack(pady=12)

    # Informacion de la iteracion
    information = tk.Label(
        window,
        text="",
        font=("Arial", 12),
        bg="#F1F5F9",
        fg="#1E293B",
        justify="left"
    )

    information.pack(pady=5)

    # Area para dibujar el grafo
    canvas = tk.Canvas(
        window,
        width=920,
        height=490,
        bg="white",
        highlightthickness=1,
        highlightbackground="#CBD5E1"
    )

    canvas.pack(pady=10)

    # Calcular la posicion de los nodos
    positions = []

    n = len(nodes)

    for i in range(n):
        positions.append([0, 0])

    ordered_nodes = []

    for i in range(n):

        if i != source and i != sink:
            ordered_nodes.append(i)

    ordered_nodes.insert(0, source)
    ordered_nodes.insert(n // 2, sink)

    for i in range(n):

        angle = math.pi + 2 * math.pi * i / n

        x = 460 + 350 * math.cos(angle)
        y = 245 + 185 * math.sin(angle)

        node = ordered_nodes[i]

        positions[node] = [x, y]


    # Dibujar los nodos y las conexiones
    def draw_graph():

        canvas.delete("all")

        step = steps[current_step]

        residual = step["residual"]
        path = step["path"]
        max_flow = step["max_flow"]
        bottleneck = step["bottleneck"]
        reachable = step["reachable"]

        # Dibujar las conexiones
        for u in range(n):
            for v in range(n):

                if u == v:
                    continue

                # Comprobar si pertenece al camino
                active = False

                for i in range(len(path) - 1):

                    if path[i] == u and path[i + 1] == v:
                        active = True

                # Comprobar si pertenece al corte minimo
                cut_edge = False

                if reachable != None:

                    if reachable[u] != -1 and reachable[v] == -1:

                        if capacity[u][v] > 0:
                            cut_edge = True

                # Seleccionar el tipo de red
                if mode == "original":

                    if capacity[u][v] == 0:
                        continue

                    flow = capacity[u][v] - residual[u][v]

                    if flow < 0:
                        flow = 0

                    label = str(flow) + "/" + str(capacity[u][v])

                else:

                    if residual[u][v] == 0 and not active:
                        continue

                    label = str(residual[u][v])

                # Coordenadas de origen y destino
                x1 = positions[u][0]
                y1 = positions[u][1]

                x2 = positions[v][0]
                y2 = positions[v][1]

                dx = x2 - x1
                dy = y2 - y1

                distance = math.sqrt(dx * dx + dy * dy)

                direction_x = dx / distance
                direction_y = dy / distance

                # Separar arcos en sentidos contrarios
                offset = 10

                start_x = x1 + direction_x * 26 - direction_y * offset
                start_y = y1 + direction_y * 26 + direction_x * offset

                end_x = x2 - direction_x * 26 - direction_y * offset
                end_y = y2 - direction_y * 26 + direction_x * offset

                color = "#64748B"
                width = 2
                dash = ()

                # Arco residual inverso
                if mode == "residual" and capacity[u][v] == 0:

                    color = "#9333EA"
                    dash = (5, 4)

                # Camino aumentante
                if active:

                    color = "#16A34A"
                    width = 4

                # Arco del corte minimo
                if cut_edge:

                    color = "#EA580C"
                    width = 4

                # Dibujar la flecha
                canvas.create_line(
                    start_x, start_y,
                    end_x, end_y,
                    fill=color,
                    width=width,
                    dash=dash,
                    arrow=tk.LAST
                )

                # Posicion de la etiqueta
                label_x = (start_x + end_x) / 2
                label_y = (start_y + end_y) / 2

                label_x -= direction_y * 12
                label_y += direction_x * 12

                canvas.create_text(
                    label_x,
                    label_y,
                    text=label,
                    fill=color,
                    font=("Arial", 11, "bold")
                )

        # Dibujar los nodos
        for i in range(n):

            x = positions[i][0]
            y = positions[i][1]

            color = "#2563EB"
            border = "#1E40AF"

            # Fuente
            if i == source:
                color = "#15803D"

            # Sumidero
            elif i == sink:
                color = "#DC2626"

            # Conjuntos del corte minimo
            if reachable != None:

                if reachable[i] != -1:
                    border = "#EA580C"
                else:
                    border = "#64748B"

            canvas.create_oval(
                x - 25,
                y - 25,
                x + 25,
                y + 25,
                fill=color,
                outline=border,
                width=3
            )

            canvas.create_text(
                x,
                y,
                text=nodes[i],
                fill="white",
                font=("Arial", 12, "bold")
            )

        # Construir el texto del camino
        path_text = ""

        for i in range(len(path)):

            path_text += nodes[path[i]]

            if i < len(path) - 1:
                path_text += " -> "

        # Mostrar informacion inicial
        if current_step == 0:

            text = "Estado inicial de la red"
            text += "\nFlujo acumulado: 0"

        # Mostrar resultado final
        elif reachable != None:

            cut_capacity = 0

            for u in range(n):
                for v in range(n):

                    if reachable[u] != -1 and reachable[v] == -1:
                        cut_capacity += capacity[u][v]

            text = "RESULTADO FINAL"
            text += "\nFlujo maximo: " + str(max_flow)
            text += " | Corte minimo: " + str(cut_capacity)

            if max_flow == cut_capacity:
                text += "\nVerificacion correcta"

        # Mostrar una iteracion
        else:

            text = "Iteracion: " + str(current_step)
            text += " | Camino: " + path_text
            text += "\nCuello de botella: " + str(bottleneck)
            text += " | Flujo acumulado: " + str(max_flow)

        text += "\nVista: Red " + mode

        information.config(text=text)


    # Regresar al estado inicial
    def first_step():

        nonlocal current_step

        current_step = 0

        draw_graph()


    # Regresar una iteracion
    def previous_step():

        nonlocal current_step

        if current_step > 0:

            current_step -= 1

            draw_graph()


    # Avanzar una iteracion
    def next_step():

        nonlocal current_step

        if current_step < len(steps) - 1:

            current_step += 1

            draw_graph()


    # Mostrar el resultado final
    def final_step():

        nonlocal current_step, mode

        current_step = len(steps) - 1
        mode = "original"

        draw_graph()


    # Mostrar la red original
    def original_view():

        nonlocal mode

        mode = "original"

        draw_graph()


    # Mostrar la red residual
    def residual_view():

        nonlocal mode

        mode = "residual"

        draw_graph()


    # Contenedor de los controles
    controls = tk.Frame(
        window,
        bg="#F1F5F9"
    )

    controls.pack(pady=8)

    tk.Button(
        controls,
        text="Inicio",
        command=first_step,
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        controls,
        text="Anterior",
        command=previous_step,
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        controls,
        text="Siguiente",
        command=next_step,
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        controls,
        text="Resultado final",
        command=final_step,
        width=15
    ).pack(side="left", padx=5)


    # Contenedor de las vistas
    views = tk.Frame(
        window,
        bg="#F1F5F9"
    )

    views.pack(pady=5)

    tk.Button(
        views,
        text="Red original",
        command=original_view,
        width=16
    ).pack(side="left", padx=5)

    tk.Button(
        views,
        text="Red residual",
        command=residual_view,
        width=16
    ).pack(side="left", padx=5)


    # Leyenda de colores
    legend = tk.Label(
        window,
        text="Verde: camino | Morado: arco inverso "
             "| Naranja: corte minimo",
        font=("Arial", 10),
        bg="#F1F5F9",
        fg="#475569"
    )

    legend.pack(pady=8)

    # Mostrar el estado inicial
    draw_graph()

    # Mantener abierta la ventana
    window.mainloop()
