class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        charset = set()
        res = []
        ct = 0
        
        for i, c in enumerate(s):
            repeat = False
            ct += 1
            if c not in charset:
                charset.add(c)
            rest = s[i + 1:]
            rest = set(rest)
            # print(c, rest, s)
            for j in charset:
                if j in rest:
                    repeat = True
                    break
            if not repeat:
                res.append(ct)
                ct = 0
            
        return res
