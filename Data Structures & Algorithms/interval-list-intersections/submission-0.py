class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        res = []
        l1, l2 = 0, 0

        while l1 < len(firstList) and l2 < len(secondList):
            if (firstList[l1][1] <= secondList[l2][1] and firstList[l1][1] >= secondList[l2][0]) or (secondList[l2][1] <= firstList[l1][1] and secondList[l2][1] >= firstList[l1][0]):
                start = max(firstList[l1][0], secondList[l2][0])
                end = min(firstList[l1][1], secondList[l2][1])
                res.append([start, end])
            if firstList[l1][1] < secondList[l2][1]:
                l1 += 1
            else:
                l2 += 1

        return res