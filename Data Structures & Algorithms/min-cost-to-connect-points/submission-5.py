def c(x1, y1, x2, y2):
            return abs(x1 - x2) + abs(y1 - y2)
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visit = set(); ans = 0; h = [(0, *points[0])]

        while len(visit) != n:
            cost, x, y = heapq.heappop(h)
            if (x, y) in visit : continue
            visit.add((x, y))
            ans += cost
            for x2, y2 in points:
                if (x2, y2) in visit : continue
                heapq.heappush(h, (c(x, y, x2, y2), x2, y2))
        return ans

            