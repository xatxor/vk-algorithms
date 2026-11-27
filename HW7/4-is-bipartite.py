from collections import deque


def is_bipartite(graph):
    color = {}

    for start in graph:
        if start in color:
            continue

        color[start] = 0
        queue = deque([start])

        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False

    return True


if __name__ == '__main__':
    assert is_bipartite({0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}) is True
    assert is_bipartite({0: [1, 2], 1: [0, 2], 2: [0, 1]}) is False
    assert is_bipartite({0: [0]}) is False
    assert is_bipartite({0: [1], 1: [0], 2: []}) is True
    assert is_bipartite({}) is True
