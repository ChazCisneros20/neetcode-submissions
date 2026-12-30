class Solution:
    def countBits(self, n: int) -> List[int]:
        table = [0] # table[0] = 0 
        for i in range(1, n+1):
            table.append((i&1) + table[i>>1])
        return table
