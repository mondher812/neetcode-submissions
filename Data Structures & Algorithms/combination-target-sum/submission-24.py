class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out = []
        
        def dfs(i,sums,path):
            if sums == target:
                out.append(path.copy())
                return
            if i >= len(nums) or sums > target:
                return

            if nums[i] + sums<=target:
                path.append(nums[i])
                dfs(i,sums+nums[i],path)
                path.pop()
            dfs(i+1,sums,path)
        dfs(0,0,[])
        return out









       





