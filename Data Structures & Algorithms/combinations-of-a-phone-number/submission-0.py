class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res, part = [], ""
        n_map = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
        n = len(digits)

        def backtrack(i):
            nonlocal part
            if i >= n:
                if part:
                    res.append(part)
                return

            num = digits[i]
            for char in n_map[num]:
                part += char
                print(part)
                backtrack(i + 1)
                part = part[:-1]
                
        backtrack(0)
        return res
