class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        n = len(g)
        m = len(s)
        left, right = 0, 0
        count = 0
        g.sort()
        s.sort()

        while left < n and right < m:
            if g[left] <= s[right]:
                count += 1
                left += 1
            right += 1
        return count


sol = Solution()
print(sol.findContentChildren([1, 2], [1, 2, 3]))
