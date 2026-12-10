class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {} 
        def dfs(n, cache):
            if n==0:
                return 1 
            if n<0:
                return 0 
            if n in cache:
                return cache[n]
            #else:
            count=0
            count+=dfs(n-1,cache) # memoization path
            count+=dfs(n-2, cache)# return cached tree values 
            cache[n]=count        # make current node cached  
            return cache[n]       # return current node's total 
        return dfs(n, cache)