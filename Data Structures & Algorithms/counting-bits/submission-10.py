class Solution:
    def initialize(self):
        table = [0]*256
        for i in range(256):
            #Get the LSB (odd/even) bit, then recursively imagine getting the n>>1 (1101 -> 110) bits as they
            #were precomputed
            table[i] = (i & 1) + table[i>>1]
        
        return table
    def countBits(self, n: int) -> List[int]:
        table = self.initialize()
        output = []
        for i in range(0, n+1):
            count=0
            count += table[(i>>0) & 0xff]  
            count += table[(i>>8) & 0xff] 
            count += table[(i>>16)& 0xff]
            count += table[(i>>24)& 0xff]
            output.append(count)
        return output
        
        