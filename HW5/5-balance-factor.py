class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        self.balance_factor = 0


def fillBalanceFactors(root):
    def height(node):
        if not node:
            return 0

        left_height = height(node.left)
        right_height = height(node.right)
        node.balance_factor = left_height - right_height
        return 1 + max(left_height, right_height)

    height(root)
    return root


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3, TreeNode(2)), TreeNode(7))
    fillBalanceFactors(root)
    assert root.balance_factor == 1
    assert root.left.balance_factor == 1
    assert root.left.left.balance_factor == 0
    assert root.right.balance_factor == 0
    assert fillBalanceFactors(None) is None
