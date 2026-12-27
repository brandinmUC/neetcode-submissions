class Solution:
    def checkValidString(self, s: str) -> bool:
        l_stack = []
        s_stack = []

        for i, c in enumerate(s):
            if c == "(":
                l_stack.append(i)
            elif c == "*":
                s_stack.append(i)
            else:
                if not l_stack and not s_stack:
                    return False
                elif l_stack:
                    l_stack.pop()
                elif s_stack:
                    s_stack.pop()

        while l_stack and s_stack:
            if l_stack.pop() > s_stack.pop():
                return False

        return not l_stack