def is_tree(graph):
    if not graph:
        return False

    start = next(iter(graph))
    visited = {start}
    stack = [(start, None)]

    while stack:
        node, parent = stack.pop()

        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            if neighbor in visited:
                return False
            visited.add(neighbor)
            stack.append((neighbor, node))

    return len(visited) == len(graph)


if __name__ == '__main__':
    assert is_tree({0: [1, 2], 1: [0], 2: [0]}) is True
    assert is_tree({0: [1, 2], 1: [0, 2], 2: [0, 1]}) is False
    assert is_tree({0: [1], 1: [0], 2: []}) is False
    assert is_tree({0: []}) is True
    assert is_tree({}) is False
