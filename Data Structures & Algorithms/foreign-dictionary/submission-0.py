class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        res = []
        adjlist = {c: set() for word in words for c in word}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            mlen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:mlen] == w2[:mlen]:
                return ""
            for j in range(mlen):
                c1, c2 = w1[j], w2[j]
                if c1 != c2:
                    adjlist[c1].add(c2)
                    break
                    
        seen = {}

        # postorder traversal
        def dfs(c):
            if c in seen:
                return seen[c]

            seen[c] = True
            for nei in adjlist[c]:
                if dfs(nei):
                    return True

            seen[c] = False
            res.append(c)

        for c in adjlist:
            if dfs(c):
                return ""
        
        res.reverse()
        res = "".join(res)
        return res
