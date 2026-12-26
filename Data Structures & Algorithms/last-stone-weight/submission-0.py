import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = stones
        heapq.heapify_max(maxHeap)
        while len(maxHeap) > 1:
            y = heapq.heappop_max(maxHeap)
            x = heapq.heappop_max(maxHeap)
            diff = y-x
            if diff:
                heapq.heappush_max(maxHeap, diff)
        if maxHeap:
            return maxHeap[0]
        else:
            return 0