class Solution:
    def longestPalindrome(self, s: str) -> int:
        ans = 0
        freq = {}
        for i in s:
            freq[i] = freq.get(i, 0) + 1
        for y in freq.values():
            if y%2 == 0:
                ans += y
            elif y%2 == 1:
                ans += y-1
        if ans < len(s):
            ans += 1
        return ans