class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invertTree(root):
    if not root:
        return None

    root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root


if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7))
    invertTree(root)
    assert root.left.val == 7
    assert root.right.val == 2
    assert root.right.left.val == 3
    assert root.right.right.val == 1
    assert invertTree(None) is None
