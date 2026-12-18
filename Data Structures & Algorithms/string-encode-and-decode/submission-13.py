class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            size = len(word)
            res += f"{size}#{word}"
        return res

    def decode(self, s: str) -> List[str]:
        res = []

        l = r = 0

        while r < len(s):
            while s[r] != "#":
                r += 1
            size = s[l:r]
            l = r + 1
            r += int(size)
            word = s[l:r + 1]
            res.append(word)
            r += 1
            l = r
        return res