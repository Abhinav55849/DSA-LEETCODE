class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        bestending = prices[0]
        total = 0

        for i in range(1,len(prices)):
            v1 = prices[i] - bestending
            if v1 > 0:
                total += v1
            bestending = prices[i]
        return  total
            
            
        