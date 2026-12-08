class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        l, r, b, t = 0, len(matrix[0]), len(matrix), 0
        res = []
        seen = set()
        row, col = 0, -1

        while (row, col + 1) not in seen and (l <= row < r) and (t <= col + 1 < b):
            while col < r - 1:
                col += 1
                if (row, col) in seen:
                    col -= 1
                    break
                seen.add((row, col))
                v = matrix[row][col]
                res.append(v)
            while row < b - 1:
                row += 1
                if (row, col) in seen:
                    row -= 1
                    break
                seen.add((row, col))                
                v = matrix[row][col]
                res.append(v)
            while col > l:
                col -= 1
                if (row, col) in seen:
                    col += 1
                    break
                seen.add((row, col))
                v = matrix[row][col]
                res.append(v)
            while row > t:
                row -= 1
                if (row, col) in seen:
                    row += 1
                    break
                seen.add((row, col))
                v = matrix[row][col]
                res.append(v)
        return res
