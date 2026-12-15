class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        elif len(nums)==2:
            return max(nums[0],nums[1])
        non_adj_house = nums[0]
        adj_house     = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            # sliding window of 2 type approach
            non_adj_house, adj_house = adj_house, max(adj_house, non_adj_house+nums[i])
        return adj_house 

        

        # BOTTOM-UP DP APPROACH:
        



        # # TOP-DOWN DP APPROACH:
        # cache={}
        # def dfs(nums, i):
        #     if i<0:
        #         return 0
        #     if i in cache:
        #         return cache[i]
        #     res = max(dfs(nums,i-1), dfs(nums, i-2)+nums[i])
        #     cache[i] = res 
        #     return res 
        # return dfs(nums, len(nums)-1)