class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == '(' or char == '{' or char == '[':
                stack.append(char)

            else:
                if not stack:
                    return False
                last = stack.pop()
                if not (
                    (last == '(' and char == ')') or 
                    (last == '{' and char == '}') or 
                    (last == '[' and char == ']')
                ):
                    return False
        return not stack


