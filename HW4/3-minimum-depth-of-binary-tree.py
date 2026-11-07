from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def minDepth(root):
    if not root:
        return 0

    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if not node.left and not node.right:
            return depth

        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))


if __name__ == "__main__":
    root = TreeNode(11, TreeNode(8, TreeNode(2, TreeNode(7)),
                                     TreeNode(9, None, TreeNode(9))),
                    TreeNode(16, None, TreeNode(6)))
    assert minDepth(root) == 3
    assert minDepth(TreeNode(1)) == 1
    assert minDepth(TreeNode(1, TreeNode(2))) == 2
    assert minDepth(None) == 0
