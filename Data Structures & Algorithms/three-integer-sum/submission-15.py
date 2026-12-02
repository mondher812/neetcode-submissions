class Solution:
    from collections import defaultdict
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()


        o = set()
        for a,i in enumerate(nums):
            mh = defaultdict(int)
            for item in nums[a+1:]:
                if item in mh:
                    t =tuple([i,mh[item],item])
                    if t not in o:
                        o.add(t)
                else:
                    mh[-(i+item)] = item
        return [ list(x) for x in o]



        
