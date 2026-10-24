def findTheDifference(a, b):
    result = 0

    for char in a:
        result ^= ord(char)
    for char in b:
        result ^= ord(char)

    return chr(result)


if __name__ == "__main__":
    assert findTheDifference("abcd", "abcde") == "e"
    assert findTheDifference("", "y") == "y"
    assert findTheDifference("aabb", "ababc") == "c"
