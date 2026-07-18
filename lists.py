class ListNode:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.set = None

class Set:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

def make_set(x):
    new_node = ListNode(x)
    new_set = Set()
    new_set.head = new_node
    new_set.tail = new_node
    new_set.length = 1
    new_node.set = new_set
    return new_node

def find_set(node):
    return node.set.head

def basic_union(node_x, node_y):
    node_x.set.tail.next_node = node_y.set.head
    node_x.set.tail = node_y.set.tail
    current_node = node_y.set.head

    while current_node is not None:
        current_node.set = node_x.set
        current_node = current_node.next_node

def heuristic_union(node_x, node_y):
    if node_x.set.length < node_y.set.length:
        primary_node = node_y
        secondary_node = node_x
    else:
        primary_node = node_x
        secondary_node = node_y

    primary_node.set.tail.next_node = secondary_node.set.head
    primary_node.set.tail = secondary_node.set.tail
    current_node = secondary_node.set.head

    while current_node is not None:
        current_node.set = primary_node.set
        current_node = current_node.next_node

    primary_node.set.length += secondary_node.set.length

