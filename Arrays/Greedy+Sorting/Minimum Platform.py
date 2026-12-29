def minPlatform(arr, dep):
    arr.sort()
    dep.sort()
    ans = count = 1
    i = 1
    j = 0

    while i < len(arr) and j < len(dep):
        if arr[i] <= dep[j]:
            count += 1
            i += 1
        else:
            count -= 1
            j += 1
        ans = max(ans, count)

    return ans


arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]
print(minPlatform(arr, dep))
