class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        s = list(s)
        stack = []
        for i, char in enumerate(s):
            if char == "(":
                stack.append((i, char)) 
            elif char == ")":
                if (stack): 
                    stack.pop()
                else:
                    s[i] = ""
        
        while (stack):
            index = stack.pop()[0]
            s[index] = ""
        
        return "".join(s)

        