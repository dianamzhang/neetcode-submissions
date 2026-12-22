class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minDay = prices[0]
        maxProfit = 0

        for p in prices:
            if p < minDay:
                minDay = p
            
            diff = abs(p - minDay)
            
            if diff > maxProfit:
                maxProfit = diff

        return maxProfit