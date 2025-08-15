def maximum_bombs(bombs):
    # Crear el grafo con conexiones (bomba i puede detonar bomba j)
    graph = build_graph(bombs)
    # Probar con cada bomba como inicio y guardar el máximo
    # Inicializa el máximo como -infinito para encontrar el máximo
    max_detonated = float("-inf")
    for i in range(len(bombs)):
        # Iniciamos un set con las bombas visitadas por cada iteración
        # porque cada bomba puede ser el inicio.
        visited = set()
        detonated = traverse(graph, i, visited)
        max_detonated = max(max_detonated, detonated)

    # Paso 4: Devolver el máximo número de detonaciones posibles
    return max_detonated


def build_graph(bombs):
    graph = {}
    for i, (x1, y1, r1) in enumerate(bombs):
        graph[i] = []
        for j, (x2, y2, _) in enumerate(bombs):
            if i != j:
                dist_sq = (x1 - x2) ** 2 + (y1 - y2) ** 2
                if dist_sq <= r1**2:
                    graph[i].append(j)
    return graph


def traverse(graph, index, visited):
    # base case; cuando se ha visitado una bomba, no se cuenta de nuevo
    if index in visited:
        return 0

    # Usar DFS para saber cuántas bombas se detonaron desde una bomba inicial
    visited.add(index)
    count = 1  # Contar la bomba inicial
    for neighbor in graph[index]:
        if neighbor not in visited:
            count += traverse(graph, neighbor, visited)
    return count


# Ejemplo de uso:
bombs = [[2, 1, 3], [6, 1, 4]]
print("Ejemplo 1: ", maximum_bombs(bombs))  # Debería imprimir 2

bombs2 = [[1, 1, 5], [10, 10, 5]]
print("Ejemplo 2: ", maximum_bombs(bombs2))  # Debería imprimir 1

bombs3 = [[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]
print("Ejemplo 3: ", maximum_bombs(bombs3))  # Debería imprimir 5
