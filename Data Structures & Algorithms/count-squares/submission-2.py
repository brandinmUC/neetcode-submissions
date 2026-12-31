class CountSquares:

    def __init__(self):
        self.coordsdict = {}
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.coordsdict[(point[0], point[1])] = self.coordsdict.get((point[0], point[1]), 0) + 1
        self.pts.append(point)
    
    def count(self, point: List[int]) -> int:
        res = 0
        x, y = point
        distdict = set()
        for cx, cy in self.pts:
            if (abs(cy - y) != abs(cx - x)) or x == cx or y == cy:
                    continue
            res += self.coordsdict.get((x, cy), 0) * self.coordsdict.get((cx, y), 0)
        return res
