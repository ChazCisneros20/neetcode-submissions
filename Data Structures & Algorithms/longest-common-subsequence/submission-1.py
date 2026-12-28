class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # two pointers
        cache={}
        def solve(str1, str2, i, j):
            if i==len(str1) or j==len(str2):
                return 0
            if (i,j) in cache:
                return cache[(i,j)]
            if str1[i]==str2[j]:
                res = 1 + solve(str1, str2, i+1, j+1)
            else:
                value1 = solve(str1, str2, i+1, j)
                value2 = solve(str1, str2, i, j+1)
                res = max(value1, value2) 
            cache[(i,j)] = res
            return res 
        return solve(text1, text2, 0, 0)