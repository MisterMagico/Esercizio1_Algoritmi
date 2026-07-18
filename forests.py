class TreeNode:
    def __init__(self, value):
        self.value = value
        self.rank = 0
        self.p = self

def make_set(x):
    new_node = TreeNode(x)
    return new_node

def find_set(node):
    if node != node.p:
        node.p = find_set(node.p)
    return node.p

def link(node_x, node_y):
    if node_x.rank > node_y.rank:
        node_y.p = node_x
    else:
        node_x.p = node_y
        if node_x.rank == node_y.rank:
            node_y.rank = node_y.rank + 1

def union(node_x, node_y):
    link(find_set(node_x), find_set(node_y))
