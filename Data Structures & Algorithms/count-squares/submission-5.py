class CountSquares:
    def __init__(self):
        self.f = collections.Counter()

    def add(self, point: List[int]) -> None:
        self.f[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        visit = set(); ans = 0
        x1, y1 = point
        for A in self.f.keys():
            x2, y2 = A
            n1 = (x1, y2)
            n2 = (x2, y1)
            if tuple(sorted([n1, n2, A])) not in visit and abs(x2 - x1) == abs(y2 - y1) and x2 != x1:
                visit.add(tuple(sorted([n1, n2, A])))
                ans += self.f[A] * self.f[n1] * self.f[n2]
        return ans
