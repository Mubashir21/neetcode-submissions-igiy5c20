class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {")":"(", "]":"[", "}":"{"}
        stack = []

        for bracket in s:
            if bracket in brackets:
                if stack and brackets[bracket] == stack.pop():
                    continue
                else:
                    return False
            else:
                stack.append(bracket)
        return not stack