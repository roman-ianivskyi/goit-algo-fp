import heapq


def dijkstra_with_heap(graph, start_node):
    """
    Dijkstra's algorithm implementation for finding the shortest paths
    in a weighted graph using a binary heap (heapq)
    """
    distances = {node: float('inf') for node in graph}
    distances[start_node] = 0

    priority_queue = [(0, start_node)]

    while priority_queue:

        dist_u, u = heapq.heappop(priority_queue)

        if dist_u > distances[u]:
            continue

        for v, weight in graph[u]:
            new_distance = dist_u + weight

            if new_distance < distances[v]:
                distances[v] = new_distance
                heapq.heappush(priority_queue, (new_distance, v))

    return distances


if __name__ == "__main__":

    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5), ('E', 1)],
        'C': [('A', 3), ('D', 1)],
        'D': [('F', 1)],
        'E': [('F', 3)],
        'F': [('A', 2)]
    }

    start_node = 'C'
    distances = dijkstra_with_heap(graph, start_node)

    print(f"Початкова вершина: {start_node}")

    print("Найкоротші відстані:")
    for node, dist in distances.items():
        if dist != float('inf'):
            print(f"\tДо {node}: {dist}")
        else:
            print(f"\tДо {node}: Немає шляху")
