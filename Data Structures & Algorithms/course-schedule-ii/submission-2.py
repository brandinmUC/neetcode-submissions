class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        seen, cycle = set(), set()
        prereqs = defaultdict(list)

        for curr, pre in prerequisites:
            prereqs[curr].append(pre)
        
        def dfs(j): # j - course
            if j in cycle:
                return False

            if j in seen:
                return True

            cycle.add(j)
            for preq in prereqs[j]:
                if not dfs(preq):
                    return False
            cycle.remove(j)
            seen.add(j)
            res.append(j)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return res
        