class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if (char == ")" or char == "]" or char == "}"):
                if (stack):
                    curr = stack.pop()
                    if (curr == "(" and char == ")"):
                        continue
                    elif (curr == "[" and char == "]"):
                        continue
                    elif (curr == "{" and char == "}"):
                        continue
                    else:
                        return False
                else:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0
        