import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []

        for x,y in points:
            dist = self.distance(x,y)
            heapq.heappush_max(max_heap, [dist, x, y])
            if len(max_heap) > k:
                heapq.heappop_max(max_heap)
        
        res = []
        while max_heap:
            dist, x, y = heapq.heappop_max(max_heap)
            res.append([x,y])
        return res


            
    def distance(self, x,y):
        # distance from origin
        return x**2 + y**2