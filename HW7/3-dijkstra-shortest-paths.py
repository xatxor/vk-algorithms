import heapq


def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    for edges in graph.values():
        for neighbor, weight in edges:
            distances.setdefault(neighbor, float('inf'))

    distances[start] = 0
    queue = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)
        if distance > distances[node]:
            continue

        for neighbor, weight in graph.get(node, []):
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

    return distances


if __name__ == '__main__':
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [],
        4: []
    }
    assert dijkstra(graph, 0) == {0: 0, 1: 3, 2: 1, 3: 4, 4: float('inf')}
    assert dijkstra({0: []}, 0) == {0: 0}
    assert dijkstra({0: [(1, 5)]}, 0) == {0: 0, 1: 5}
