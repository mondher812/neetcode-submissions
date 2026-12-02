class Solution:
    from collections import defaultdict
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = []
        counts = defaultdict(int)
        for item in nums:
            counts[item]+=1
        


        for item in counts.keys():
            heapq.heappush(h,(counts[item],item))
            if len(h) >k:
                heapq.heappop(h)
        return [ x[1] for x in h]

     