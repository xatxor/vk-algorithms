def maxMinMultiplication(data):
    if not data or data[0] is None:
        return None

    i = 0
    while 2 * i + 1 < len(data) and data[2 * i + 1] is not None:
        i = 2 * i + 1
    min_value = data[i]

    i = 0
    while 2 * i + 2 < len(data) and data[2 * i + 2] is not None:
        i = 2 * i + 2
    max_value = data[i]

    return min_value * max_value


if __name__ == "__main__":
    assert maxMinMultiplication([16, 12, 18, 11, 15, 17, 21,
                                 None, None, None, None, None, None, 19, 24]) == 264
    assert maxMinMultiplication([2, 1, 3]) == 3
    assert maxMinMultiplication([2, None, 3]) == 6
    assert maxMinMultiplication([7]) == 49
    assert maxMinMultiplication([]) is None
