def minCopyTime(n, x, y):
    if n <= 0:
        return 0

    first = min(x, y)
    left = 0
    right = first * (n - 1)

    while left < right:
        mid = (left + right) // 2
        copies = mid // x + mid // y

        if copies >= n - 1:
            right = mid
        else:
            left = mid + 1

    return first + left


if __name__ == "__main__":
    assert minCopyTime(1, 1, 2) == 1
    assert minCopyTime(4, 1, 2) == 3
    assert minCopyTime(5, 1, 1) == 3
    assert minCopyTime(0, 2, 3) == 0
