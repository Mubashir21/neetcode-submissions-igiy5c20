class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        items.sort()
        newItems = []
        prevP, prevB = items[0][0], items[0][1]
        for p, b in items[1:]:
            if prevP == p:
                prevB = max(prevB, b)
            else:
                newItems.append([prevP, prevB])
                prevP = p
                prevB = b
        newItems.append([prevP, prevB])
        res = []
        for q in queries:
            curB = 0
            for p, b in newItems:
                if q >= p:
                    curB = max(curB, b)
            res.append(curB)
        return res