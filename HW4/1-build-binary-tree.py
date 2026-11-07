class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def buildTree(arr, i=0):
    if i >= len(arr) or arr[i] is None:
        return None

    root = TreeNode(arr[i])
    root.left = buildTree(arr, 2 * i + 1)
    root.right = buildTree(arr, 2 * i + 2)
    return root


if __name__ == "__main__":
    root = buildTree([8, 9, 11, 7, 16, 3, 1])
    assert root.val == 8
    assert root.left.val == 9
    assert root.left.right.val == 16
    assert root.right.left.val == 3
    assert buildTree([]) is None
    assert buildTree([1, None, 2]).right.val == 2
