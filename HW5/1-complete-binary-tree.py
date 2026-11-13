from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isCompleteTree(root):
    if not root:
        return True

    queue = deque([root])
    found_empty = False

    while queue:
        node = queue.popleft()
        if node is None:
            found_empty = True
            continue

        if found_empty:
            return False

        queue.append(node.left)
        queue.append(node.right)

    return True


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6)))
    assert isCompleteTree(root)
    assert isCompleteTree(None)
    assert not isCompleteTree(TreeNode(1, None, TreeNode(2)))
    assert not isCompleteTree(TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3)))
