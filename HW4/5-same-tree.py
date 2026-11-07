class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSameTree(a, b):
    if not a or not b:
        return a is b

    return (a.val == b.val
            and isSameTree(a.left, b.left)
            and isSameTree(a.right, b.right))


if __name__ == "__main__":
    a = TreeNode(1, TreeNode(2), TreeNode(3))
    b = TreeNode(1, TreeNode(2), TreeNode(3))
    assert isSameTree(a, b)
    b.right.val = 4
    assert not isSameTree(a, b)
    assert not isSameTree(a, None)
    assert isSameTree(None, None)
