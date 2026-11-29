class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        # dp = [[True * len(s1)] * i for i in range(len(s2))]
        dp = {}

        def dfs(i, j):
            key = (i, j)
            if i == len(s1) and j == len(s2):
                return True

            if key in dp:
                return dp[key]

            if i < len(s1) and s1[i] == s3[i + j] and dfs(i + 1, j):
                return True

            if j < len(s2) and s2[j] == s3[i + j] and dfs(i, j + 1):
                return True

            dp[key] = False
            return False

        return dfs(0, 0)
    