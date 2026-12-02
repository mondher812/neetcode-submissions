class Solution:
    from collections import defaultdict
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        o = []
        for a,i in enumerate(nums):
            if i > 0:
                break
            if a> 0 and nums[a-1] == i:
                continue
            else:
                l = a+1
                r = len(nums)-1
                while l < r:
                    ts= nums[l] + nums[r] +i
                    if ts <0:
                        l+=1
                    elif ts>0:
                        r-=1

                    else:
                        o.append([i,nums[l],nums[r]])
                        r-=1
                        l+=1
                        while nums[l] == nums[l-1] and l<r:
                            l+=1
        return o



   