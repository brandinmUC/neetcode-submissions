class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(img), len(img[0])
        directions = [[0, 1], [1, 0], [-1, 0], [0, -1], 
                        [1, 1], [-1, -1], [-1, 1], [1, -1]]
        res = []

        for row in range(ROWS):
            r = []
            for col in range(COLS):
                arr = []
                arr.append(img[row][col])
                for dr, dc in directions:
                    nr, nc = dr + row, dc + col
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        arr.append(img[nr][nc])
                r.append(sum(arr) // len(arr))
            res.append(r)
        return res
