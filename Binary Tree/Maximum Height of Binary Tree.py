from collections import deque


# Definition for a binary tree node.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


"""
            Drink
           /     \
        Hot       Cold
       /   \      /   \
   Coffee  Tea  Cola  Fanta

"""

drink = Node("drink")
hot = Node("hot")
cold = Node("cold")
coffee = Node("coffee")
tea = Node("tea")
cola = Node("cola")
fanta = Node("fanta")

hot.left = coffee
hot.right = tea
cold.left = cola
cold.right = fanta
drink.left = hot
drink.right = cold


class Solution:
    def DFS_Approach(self, root):
        if root is None:
            return 0

        left_height = self.DFS_Approach(root.left)
        right_height = self.DFS_Approach(root.right)

        return 1 + max(left_height, right_height)

    def BFS_Approach(self, root):
        queue = deque([])
        height = 0
        queue.append(root)
        while len(queue) != 0:
            level_size = len(queue)
            height += 1
            for _ in range(level_size):
                e = queue.popleft()
                if e.left is not None:
                    queue.append(e.left)
                if e.right is not None:
                    queue.append(e.right)
        return height


sol = Solution()
print(sol.BFS_Approach(drink))
print(sol.DFS_Approach(drink))
