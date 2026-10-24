from collections import Counter


def groupAnagrams(strs):
    groups = {}

    for word in strs:
        key = frozenset(Counter(word).items())
        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    return list(groups.values())


if __name__ == "__main__":
    result = groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert {frozenset(group) for group in result} == {
        frozenset(["eat", "tea", "ate"]),
        frozenset(["tan", "nat"]),
        frozenset(["bat"]),
    }
    assert groupAnagrams([""]) == [[""]]
