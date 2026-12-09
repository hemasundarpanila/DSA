class Solution:
    def longestPalindrome(self, s: str) -> int:
        res = 0
        for ch in set(s):
            count = s.count(ch)
            res += (count // 2) * 2
        if res < len(s):
            res += 1
        return res

        