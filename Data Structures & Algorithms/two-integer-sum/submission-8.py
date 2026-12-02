class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        need = {}
        for i,item in enumerate(nums):
            if item in need:
                return [need[item],i]
            else:
                need[target - item] =i
    