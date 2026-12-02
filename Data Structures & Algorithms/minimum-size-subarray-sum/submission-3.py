class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        cur_s = 0
        cur_l = 100001
        for r in range(len(nums)):
            cur_s +=nums[r]
            while cur_s>=target:
                cur_l = min(cur_l,r+1-l)
                cur_s -= nums[l]
                l+=1
                
        if cur_l == 100001:
            return 0
        else:
            return cur_l
        



        