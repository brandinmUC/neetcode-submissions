class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        charmap = {}
        res = []
        ct = 0
        end = 0

        for i, c in enumerate(s):
            charmap[c] = i

        for i, c in enumerate(s):
            ct += 1
            ce = charmap[c]
            end = max(ce, end)

            if i == end:
                res.append(ct)
                ct = 0
            
        return res
