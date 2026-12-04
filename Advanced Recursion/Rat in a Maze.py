############################# Solution 1 #################################


def findPathHelper(i, j, a, n, move, ans, vis):
    if i == n - 1 and j == n - 1:
        ans.append(move)
        return

    # Downward
    if i + 1 < n and a[i + 1][j] == 1 and vis[i + 1][j] == 0:
        vis[i][j] = 1
        findPathHelper(i + 1, j, a, n, move + "D", ans, vis)
        vis[i][j] = 0
    # leftside
    if j - 1 >= 0 and a[i][j - 1] == 1 and vis[i][j - 1] == 0:
        vis[i][j] = 1
        findPathHelper(i, j - 1, a, n, move + "L", ans, vis)
        vis[i][j] = 0
    # Rightside
    if j + 1 < n and a[i][j + 1] == 1 and vis[i][j + 1] == 0:
        vis[i][j] = 1
        findPathHelper(i, j + 1, a, n, move + "R", ans, vis)
        vis[i][j] = 0
    # Upward
    if i - 1 >= 0 and a[i - 1][j] == 1 and vis[i - 1][j] == 0:
        vis[i][j] = 1
        findPathHelper(i - 1, j, a, n, move + "U", ans, vis)
        vis[i][j] = 0


def ratMaze(matrix):
    n = len(matrix)
    ans = []
    vis = [[0 for _ in range(n)] for _ in range(n)]
    if matrix[0][0] != 0:
        findPathHelper(0, 0, matrix, n, "", ans, vis)
    return ans


matrix = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 1]]
path = ratMaze(matrix)
print(path)

# Time Complexity
# TC = O(4^(N²)) (worst case)

# Space Complexity
# vis matrix: O(N²)
# Recursion stack: O(N²)
# SC = O(N²) + O(N²) = O(N²)


############################# Solution 2 #################################


def backtrack(maze, n, output, substr, r, c):
    if r < 0 or r >= n or c < 0 or c >= n:
        return
    if maze[r][c] == 0:
        return
    if (r == n - 1) and (c == n - 1):
        output.append(substr)
        return

    if maze[r][c] == 1:
        # substr+="D"
        maze[r][c] = 0
        backtrack(maze, n, output, substr + "D", r + 1, c)
        backtrack(maze, n, output, substr + "L", r, c - 1)
        backtrack(maze, n, output, substr + "R", r, c + 1)
        backtrack(maze, n, output, substr + "U", r - 1, c)
        maze[r][c] = 1


def ratInMaze(maze):
    # code here
    n = len(maze)  # no. of rows & cols
    output = []

    backtrack(maze, n, output, "", 0, 0)
    return output


matrix = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 1]]
path = ratInMaze(matrix)
print(path)


# Time Complexity
# TC = O(4^(N²))

# Space Complexity
# SC = O(N²)
