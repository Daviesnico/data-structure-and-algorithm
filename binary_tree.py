"""Binary tree and traversal functions for the supplied numbered tree."""


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def level_order(root):
    if root is None:
        return []
    queue, result = [root], []
    while queue:
        node = queue.pop(0)
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def build_assignment_tree():
    nodes = {value: Node(value) for value in range(1, 32)}
    for value in range(1, 16):
        nodes[value].left = nodes[2 * value]
        nodes[value].right = nodes[2 * value + 1]
    return nodes[1]
