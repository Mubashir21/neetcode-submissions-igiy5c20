class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        key = sorted(s1)
        l = 0
        size = len(s1)
        
        for r in range(size - 1, len(s2)):
            section = sorted(s2[l:r + 1])

            if section == key:
                return True
            l += 1

        return False