class MedianFinder:

    def __init__(self):
        self.heapl, self.heapr = [], [] #l - maxheap of smaller elements, r - minheap of greater elements
        self.lsize, self.rsize = 0, 0
        self.size = 0

    def addNum(self, num: int) -> None:
        if self.lsize == 0:
            heapq.heappush_max(self.heapl, num)
            self.lsize += 1
        elif self.rsize < self.lsize:
            if num < self.heapl[0]:
                v = heapq.heappop_max(self.heapl)
                heapq.heappush_max(self.heapl, num)
                heapq.heappush(self.heapr, v)
            else:
                heapq.heappush(self.heapr, num)
            self.rsize += 1
        else:
            if num <= self.heapr[0]:
                heapq.heappush_max(self.heapl, num)
            else:
                v = heapq.heappop(self.heapr)
                heapq.heappush(self.heapr, num)
                heapq.heappush_max(self.heapl, v)
            self.lsize += 1
        self.size = self.lsize + self.rsize      

    def findMedian(self) -> float:
        if self.size % 2 == 1: # odd & > 1
            if self.lsize > self.rsize:
                return self.heapl[0]
                # print(heapl)     
            return self.heapr[0]

        return (self.heapl[0] + self.heapr[0]) / 2

