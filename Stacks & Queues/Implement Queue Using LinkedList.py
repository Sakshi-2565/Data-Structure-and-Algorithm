class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def push(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def pop(self):
        if self.front is None:
            return -1
        popped = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None
        return popped

    def display(self):
        current = self.front
        values = []
        while current is not None:
            values.append(str(current.data))
            current = current.next
        print(" -> ".join(values) + " -> None" if values else "Empty")


q = Queue()
print(q.push(1))
print(q.push(2))
print(q.push(3))
print(q.display())
print(q.pop())
