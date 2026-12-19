class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        B,S = 0, 1
        max_val = 0
        while S < len(prices):
            if prices[S] < prices[B]:
                B = S
                S += 1
            else:
                max_val= max(max_val, (prices[S] - prices[B]))
                S += 1
        return max_val

        