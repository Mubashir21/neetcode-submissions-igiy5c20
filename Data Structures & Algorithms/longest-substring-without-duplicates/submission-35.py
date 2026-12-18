class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l = 0
        dups = {}

        for r in range(len(s)):
            dups[s[r]] = dups.get(s[r], 0) + 1

            if dups[s[r]] > 1:
                while dups[s[r]] > 1:
                    dups[s[l]] -= 1
                    l += 1
            res = max(res, r - l + 1)
        return res