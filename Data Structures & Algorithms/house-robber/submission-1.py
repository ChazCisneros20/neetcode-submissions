class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return max(nums[0], nums[1])
        # the pattern is [...[a][b][c]...] where it is either:
        # 1. rob curr house; skip adjacent house; f(a) + c 
        # or 
        # 2. skipp curr house; use adjacent house; f(b) 
        non_adj_house = nums[0]
        adj_house     = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            # rob/skip
            non_adj_house, adj_house = adj_house, max(non_adj_house + nums[i], adj_house)
        return adj_house 
            
