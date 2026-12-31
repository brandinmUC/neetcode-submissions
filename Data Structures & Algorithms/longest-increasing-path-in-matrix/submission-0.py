class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        ROWS, COLS = len(matrix), len(matrix[0])

        def dfs(row, col, prev):
            if row < 0 or row == ROWS or col < 0 or col == COLS or matrix[row][col] <= prev:
                return 0

            if (row, col) in dp:
                return dp[(row, col)]

            res = 1
            res = max(res, 1 + dfs(row + 1, col, matrix[row][col]))
            res = max(res, 1 + dfs(row - 1, col, matrix[row][col]))
            res = max(res, 1 + dfs(row, col + 1, matrix[row][col]))
            res = max(res, 1 + dfs(row, col - 1, matrix[row][col]))
            dp[(row, col)] = res
            return res

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, -1)
        return max(dp.values())
            