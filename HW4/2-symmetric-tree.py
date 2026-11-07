class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSymmetric(root):
    def isMirror(left, right):
        if not left or not right:
            return left is right

        return (left.val == right.val
                and isMirror(left.left, right.right)
                and isMirror(left.right, right.left))

    if not root:
        return True

    return isMirror(root.left, root.right)


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
                    TreeNode(2, TreeNode(4), TreeNode(3)))
    assert isSymmetric(root)
    root.right.left.val = 5
    assert not isSymmetric(root)
    assert isSymmetric(None)
    assert isSymmetric(TreeNode(1))
