class Solution:
    def reverseBits(self, n: int) -> int:
        res=0
        for i in range(32):
            ourBit = (n>>i) & 1 # we obtain our digit by doing & 1. 0001 
            # however each iteration should place the 0001's 1 to the leftmost
            # position and iterate it rightward by 1 each iteration. 
            # 1.) 0001->1000 2.) 0010-> 0100 3.) 0100->0010 4.) 1000->0001 
            # b/c we are REVERSING the bits 
            res = res | (ourBit<<31-i)
        return res 