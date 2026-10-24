def mySqrt(x):
    left = 0
    right = x + 1

    while left + 1 < right:
        mid = (left + right) // 2
        if mid * mid <= x:
            left = mid
        else:
            right = mid

    return left


if __name__ == "__main__":
    assert mySqrt(0) == 0
    assert mySqrt(4) == 2
    assert mySqrt(8) == 2
    assert mySqrt(100) == 10
