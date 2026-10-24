def twoSum(nums, target):
    seen = {}

    for num in nums:
        other = target - num
        if other in seen:
            return [other, num]
        seen[num] = True

    return []


if __name__ == "__main__":
    assert twoSum([2, 7, 11, 15], 9) == [2, 7]
    assert twoSum([3, 3], 6) == [3, 3]
    assert twoSum([1, 2, 3], 10) == []
