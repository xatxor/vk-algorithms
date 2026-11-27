def findLengthOfLCIS(nums):
    if not nums:
        return 0

    current = 1
    longest = 1

    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            current = 1
        longest = max(longest, current)

    return longest


if __name__ == "__main__":
    assert findLengthOfLCIS([3, 2, 8, 9, 5, 10]) == 3
    assert findLengthOfLCIS([1, 2, 7, 9, 0, 10]) == 4
    assert findLengthOfLCIS([8, 8, 8, 8]) == 1
    assert findLengthOfLCIS([]) == 0
    assert findLengthOfLCIS([5]) == 1
