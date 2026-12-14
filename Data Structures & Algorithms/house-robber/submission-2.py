class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return max(nums[0], nums[1])

        cache={}
        def rob_topdown(nums, i):
            if i<0:
                return 0 
            if i in cache:
                return cache[i]
            adj_house = rob_topdown(nums, i-1)
            non_adj_house = rob_topdown(nums, i-2) + nums[i]
            res = max(non_adj_house, adj_house)
            cache[i] = res 
            return res 

        return rob_topdown(nums, len(nums)-1)