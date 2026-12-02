class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before = [1] * len(nums)
        after = [1]* len(nums)
        for i in range(1,len(nums)):
            before[i] = before[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            after[i] = after[i+1]* nums[i+1]
        out= []
        for i in range(len(nums)):
            out.append(before[i]*after[i])
        return out

        
