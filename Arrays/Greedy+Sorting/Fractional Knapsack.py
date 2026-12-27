class Solution:
    def fractionalKnapsack(self, val, wt, capacity):
        items = list(zip(val, wt))

        items.sort(key=lambda x: x[0] / x[1], reverse=True)

        total = 0.0

        for value, weight in items:
            if weight <= capacity:
                total += value
                capacity -= weight
            else:
                total += value * capacity / weight
                break

        return round(total, 6)


val = [60, 100, 120]
wt = [10, 20, 30]
capacity = 50


obj = Solution()
result = obj.fractionalKnapsack(val, wt, capacity)

print("Maximum value:", f"{result:.6f}")
