class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []
        for item in nums:
            if len(h)<k:
                heapq.heappush(h,item)
            else:
                if item > h[0]:
                    heapq.heappop(h)
                    heapq.heappush(h,item)
        return h[0]

                
        