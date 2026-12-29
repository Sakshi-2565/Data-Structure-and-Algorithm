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

print(drink.left.right.value)
