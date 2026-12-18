class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1:
            return 0
        L,R = 0, 1
        max_sell = 0 

        while R < len(prices):
            if prices[L] < prices[R]: # then consider current sell value
                if prices[R]-prices[L] > max_sell:
                    max_sell = prices[R]-prices[L]
                R+=1
            else: # if prices[L] >= prices[R] ; mean's R is pointing to something smaller (we want that)
                # we want this because definitively it means that 
                # this current prices[L] is useless as the value in front of it 
                # will always yield higher sell. 
                L = R 
                R+=1 
            # we arent incrementing 1 b/c why would we? if in an O(n) pass we see no 
            # value is smaller than it, then its no use to even try new L positions. 
        return max_sell