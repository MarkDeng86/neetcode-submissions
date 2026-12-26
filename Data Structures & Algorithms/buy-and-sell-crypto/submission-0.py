class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest_buy = prices[0]
        profit = 0
        for i in prices:
            dif = i - lowest_buy
            if i - lowest_buy > profit:
                profit = dif

            if i < lowest_buy:
                lowest_buy = i
            
        return profit

