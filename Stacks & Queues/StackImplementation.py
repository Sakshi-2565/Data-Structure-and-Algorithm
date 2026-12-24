class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if len(self.items) == 0:
            return "Empty Stack"
        e = self.items.pop()
        return e

    def top(self):
        if len(self.items) == 0:
            return "Stack Is Empty"
        top = self.items[-1]
        return top

    def size(self):
        length = len(self.items)
        return length


stack = Stack()
stack.push(12)
stack.push(13)
stack.push(14)
stack.push(15)
stack.push(16)
stack.push(17)
print(stack.pop())
print(stack.top())
print(stack.size())
