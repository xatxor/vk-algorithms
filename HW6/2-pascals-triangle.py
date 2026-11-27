def generate(numRows):
    triangle = []

    for i in range(numRows):
        row = [1] * (i + 1)

        for j in range(1, i):
            row[j] = triangle[-1][j - 1] + triangle[-1][j]

        triangle.append(row)

    return triangle


if __name__ == "__main__":
    assert generate(0) == []
    assert generate(1) == [[1]]
    assert generate(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]
