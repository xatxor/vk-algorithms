class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def kthSmallest(root, k):
    stack = []
    node = root

    while stack or node:
        while node:
            stack.append(node)
            node = node.left

        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right

    return None


def kthLargest(root, k):
    stack = []
    node = root

    while stack or node:
        while node:
            stack.append(node)
            node = node.right

        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.left

    return None


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(8, TreeNode(6)))
    assert kthSmallest(root, 3) == 4
    assert kthLargest(root, 2) == 6
    assert kthSmallest(root, 10) is None
    assert kthLargest(None, 1) is None
