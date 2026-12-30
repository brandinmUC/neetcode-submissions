class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]
        seen = set()
        minheap = [[grid[0][0], 0, 0]]
        
        seen.add((0, 0))

        while minheap:
            hv, hr, hc = heapq.heappop(minheap) # val, row, col

            if hr == N - 1 and hc == N - 1:
                return hv

            for dr, dc in directions:
                nr, nc = dr + hr, dc + hc
                if 0 <= nr < N and 0 <= nc < N and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    heapq.heappush(minheap, [max(hv, grid[nr][nc]), nr, nc])
                