def feedAnimals(animals, portions):
    animals = sorted(animals)
    portions = sorted(portions)
    i = 0
    j = 0

    while i < len(animals) and j < len(portions):
        if portions[j] >= animals[i]:
            i += 1
        j += 1

    return i


if __name__ == "__main__":
    assert feedAnimals([2, 1, 3], [1, 2]) == 2
    assert feedAnimals([4, 5], [1, 2, 3]) == 0
    assert feedAnimals([1, 2, 3], [3, 3, 3]) == 3
