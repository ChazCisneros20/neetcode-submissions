class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums_set = set(nums) # convert each into a hashset
        for i in range(0, len(nums)+1):
            if i not in nums_set:
                return i 
        
