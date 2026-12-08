class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_lst = defaultdict(set)
        res = 1

        for v1, v2 in edges:
            adj_lst[v1].add(v2)
            adj_lst[v2].add(v1)

        print(adj_lst)
        seen = [False] * n
        def dfs(node):
            for nei in adj_lst[node]:
                if not seen[nei]:
                    seen[nei] = True
                    dfs(nei)  

        res = 0
        for node in range(n):
            if not seen[node]:
                seen[node] = True
                dfs(node)
                res += 1
                
        return res
