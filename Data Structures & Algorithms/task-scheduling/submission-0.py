class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n == 0:
            return len(tasks)

        counts = {}
        q = deque()
        cycles = 0

        for i in tasks:
            counts[i] = counts.get(i, 0) + 1
        
        maxheap = [val for val in counts.values()]
        heapq.heapify_max(maxheap)

        while maxheap or q:
            cycles += 1

            if maxheap:
                ct = heapq.heappop_max(maxheap) - 1
                if ct:
                    q.append([ct, cycles + n])    

            if q and q[0][1] == cycles:
                heapq.heappush_max(maxheap, q.popleft()[0])

        return cycles
