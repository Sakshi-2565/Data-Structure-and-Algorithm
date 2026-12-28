#############  Approach 1 ####################


def findMin(n):

    coins = [1, 2, 5, 10, 20, 50, 100, 200, 500, 2000]
    j = len(coins) - 1
    total = 0
    count = 0
    while n > total:
        if n - total >= coins[j]:
            total += coins[j]
            count += 1
        elif n - total < coins[j]:
            j -= 1
    return count


print(findMin(3954))


#############  Approach 2 ####################


def findMin(n):
    coins = [1, 2, 5, 10, 20, 50, 100, 200, 500, 2000]

    count = 0

    for coin in reversed(coins):
        count += n // coin
        n %= coin

    return count


print(findMin(3954))

######### Approach 3 #############


def minPartition(N):
    coins = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

    i = 0
    result = []
    total = N

    while total > 0:
        if total >= coins[i]:
            result.append(coins[i])
            total = total - coins[i]
        else:
            i += 1

    return len(result)


print(minPartition(3954))
