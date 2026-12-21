class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, part = [], []
        n = len(s)

        def backtrack(i): #consider odd and even cases
            if i >= n:
                res.append(part.copy())
                return

            for j in range(i, n):
                sub = s[i:j + 1]
                if sub[::-1] == sub:
                    part.append(sub)
                    backtrack(j + 1)
                    part.pop()

        backtrack(0)
        return res
