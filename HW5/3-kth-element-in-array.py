import heapq


def kthSmallest(nums, k):
    if k < 1 or k > len(nums):
        return None

    heap = []
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, -num)
        elif num < -heap[0]:
            heapq.heapreplace(heap, -num)

    return -heap[0]


def kthLargest(nums, k):
    if k < 1 or k > len(nums):
        return None

    heap = []
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heapreplace(heap, num)

    return heap[0]


if __name__ == "__main__":
    assert kthSmallest([7, 3, 9, 1, 5], 2) == 3
    assert kthLargest([7, 3, 9, 1, 5], 2) == 7
    assert kthSmallest([2, 2, 1], 2) == 2
    assert kthLargest([-4, -2, -7], 1) == -2
    assert kthSmallest([], 1) is None
