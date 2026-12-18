class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        res = 0
        maxfreq = 0
        l = 0

        for r in range(len(s)):
            seen[s[r]] = 1 + seen.get(s[r], 0)
            maxfreq = max(maxfreq, seen[s[r]])

            while (r - l + 1) - maxfreq > k:
                seen[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)

        return res