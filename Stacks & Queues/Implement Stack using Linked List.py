class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return -1
        popped = self.top.data
        self.top = self.top.next
        return popped

    def display(self):
        current = self.top
        values = []
        while current is not None:
            values.append(str(current.data))
            current = current.next
        print(" -> ".join(values) + " -> None" if values else "Empty")


q = Stack()
print(q.push(1))
print(q.push(2))
print(q.push(3))
print(q.display())
print(q.top.data)
print(q.pop())
