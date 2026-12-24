from collections import deque


class StackUsingQueue:
    def __init__(self):
        self.queue = deque()

    def is_empty(self):
        return len(self.queue) == 0

    def push(self, item):
        self.queue.append(item)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self):
        if len(self.queue) == 0:
            return "Empty is Stack"
        e = self.queue.popleft()
        return e

    def peek(self):
        if len(self.queue) == 0:
            return "Stack Is Empty"
        top = self.queue[0]
        return top

    def size(self):
        length = len(self.queue)
        return length


stack = StackUsingQueue()
stack.push(12)
stack.push(13)
stack.push(14)
stack.push(15)
stack.push(16)
stack.push(17)
print(stack.pop())
print(stack.peek())
print(stack.size())
