class Solution:
    def rob(self, nums: List[int]) -> int:
        cache={}
        def dfs(nums, i):
            if i<0:
                return 0
            if i in cache:
                return cache[i]
            res = max(dfs(nums,i-1), dfs(nums, i-2)+nums[i])
            cache[i] = res 
            return res 
        return dfs(nums, len(nums)-1)