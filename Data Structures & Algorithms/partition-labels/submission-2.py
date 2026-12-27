class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        charmap = {}
        res = []
        ct = 0
        end = 0

        for i, c in enumerate(s):
            ct += 1
            if c not in charmap:
                for j in range(i, len(s)):
                    char = s[j]
                    if char == c:
                        charmap[c] = j
                        if j > end:
                            end = j
            if i == end:
                res.append(ct)
                ct = 0
            
        return res
