class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_lst = defaultdict(set)

        for src, dst in edges:
            adj_lst[src].add(dst)
            adj_lst[dst].add(src)

        # print(adj_lst)
        visit = set()
        def dfs(node, par):
            if node in visit:
                return False

            visit.add(node)
            for nei in adj_lst[node]:
                if nei == par:
                    continue
                if not dfs(nei, node):
                    return False
            return True

        return dfs(0, -1) and len(visit) == n
