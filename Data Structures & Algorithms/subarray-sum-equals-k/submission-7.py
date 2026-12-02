class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        from collections import defaultdict

        sums = defaultdict(int)
        sums[0] = 1
        s = 0
        out = 0
        for item in nums:
            s+=item
            if sums[s-k]>0:
                out+=sums[s-k]
            sums[s]+=1
        return out



        