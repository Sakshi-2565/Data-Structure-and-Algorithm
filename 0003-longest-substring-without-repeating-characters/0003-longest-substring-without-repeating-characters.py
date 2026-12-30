class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_dict = dict()
        maxi = 0
        i = j=0
        while j < len(s):
            if s[j] in my_dict:
                i = max(i,my_dict[s[j]] + 1)
            my_dict[s[j]] = j
            maxi = max(maxi, j - i+1)
            j += 1
        return maxi