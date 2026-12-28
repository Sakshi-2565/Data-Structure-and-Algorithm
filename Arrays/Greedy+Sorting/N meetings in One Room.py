def max_meetings(start, end):
    meetings = sorted(zip(start, end), key=lambda m: m[1])
    count = 0
    free_after = -1
    for s, e in meetings:
        if s > free_after:
            count += 1
            free_after = e
    return count


print(max_meetings([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))
print(max_meetings([10, 12, 20], [20, 25, 30]))
