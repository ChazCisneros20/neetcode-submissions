class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L = 0 
        R = len(numbers)-1
        while L<R: # don't let cross 
            if numbers[L]+numbers[R] < target: # too small. increase the amount
                L+=1
            elif numbers[L]+numbers[R] > target: # too large. decrease the amount
                R-=1 
            else:
                return [L+1, R+1]
        return 
        