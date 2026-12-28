class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # 2D-DP bottom-up iterative approach using two arrays
        # TC: O(n*m) SC: (m)
        n = len(text1)
        m = len(text2) 
        prevRow = [0]*(m+1) 
        for i in range(n-1, -1, -1):
            currRow = [0]*(m+1)
            # iterate each column right-to-left
            for j in range(m-1, -1, -1):
                if text1[i]==text2[j]: # if this row's letter is == this col's letter
                    currRow[j] = 1 + prevRow[j+1] 
                else:
                    currRow[j] = max(currRow[j+1], prevRow[j])
            prevRow = currRow 
        return prevRow[0]
