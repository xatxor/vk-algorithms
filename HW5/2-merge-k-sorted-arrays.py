import heapq


def mergeKSortedArrays(arrays):
    heap = []

    for i, arr in enumerate(arrays):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))

    result = []
    while heap:
        num, i, j = heapq.heappop(heap)
        result.append(num)

        if j + 1 < len(arrays[i]):
            heapq.heappush(heap, (arrays[i][j + 1], i, j + 1))

    return result


if __name__ == "__main__":
    assert mergeKSortedArrays([[1, 4, 7], [2, 5], [3, 6, 8]]) == list(range(1, 9))
    assert mergeKSortedArrays([[], [1, 1], []]) == [1, 1]
    assert mergeKSortedArrays([]) == []
