class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window
        l, n, profit = 0, len(prices), 0
        for r in range(1, n):
            while prices[r] < prices[l]:
                l = r
            profit = max(profit, prices[r] - prices[l])
        return profit if n > 1 else 0
