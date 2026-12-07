class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit = 0
        b = 0
        for s in range(b + 1,len(prices)):
            if prices[s] < prices[b]:
                b = s 
            p  = prices[s] - prices[b]
            if p > profit:
                profit = p
        return profit  
        