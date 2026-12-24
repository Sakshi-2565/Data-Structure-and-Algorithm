class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items)

    def enqueue(self, item):
        self.items.append(item)
        return self.items

    def dequeue(self):
        if len(self.items) == 0:
            return "Queue Empty"
        self.items.remove(self.items[0])

    def front(self):
        if len(self.items) == 0:
            return "Queue Is Empty"
        return self.items[0]

    def rear(self):
        if len(self.items) == 0:
            return "Queue Is Empty"
        return self.items[-1]

    def size(self):
        return len(self.items)


que = Queue()
print(que.enqueue(1))
print(que.enqueue(2))
print(que.enqueue(3))
print(que.enqueue(4))
print(que.enqueue(5))
print(que.dequeue())
print(que.front())
print(que.is_empty())
print(que.rear())
print(que.size())
