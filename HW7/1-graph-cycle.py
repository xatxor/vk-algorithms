def has_cycle(graph, directed=False):
    if directed:
        state = {}

        def dfs(node):
            state[node] = 1
            for neighbor in graph.get(node, []):
                if state.get(neighbor) == 1:
                    return True
                if state.get(neighbor, 0) == 0 and dfs(neighbor):
                    return True
            state[node] = 2
            return False

        for node in graph:
            if state.get(node, 0) == 0 and dfs(node):
                return True
        return False

    visited = set()

    for start in graph:
        if start in visited:
            continue

        stack = [(start, None)]
        visited.add(start)

        while stack:
            node, parent = stack.pop()
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append((neighbor, node))
                elif neighbor != parent:
                    return True

    return False


if __name__ == '__main__':
    assert has_cycle({0: [1], 1: [0, 2], 2: [1]}) is False
    assert has_cycle({0: [1, 2], 1: [0, 2], 2: [0, 1]}) is True
    assert has_cycle({0: [], 1: [2], 2: [1]}) is False
    assert has_cycle({0: [1], 1: [2], 2: [0]}, directed=True) is True
    assert has_cycle({0: [1], 1: [2], 2: []}, directed=True) is False
