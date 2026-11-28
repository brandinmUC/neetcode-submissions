class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}  # (idx, buy/sell) : mProfit

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            key = (i, buying)
            if key in dp:
                return dp[key]

            price = prices[i]
            cooldown = dfs(i + 1, buying)
            if buying:
                buy = dfs(i + 1, False) - price
                dp[key] = max(buy, cooldown)
            else:
                sell = dfs(i + 2, True) + price
                dp[key] = max(sell, cooldown)
            return dp[key]

        return dfs(0, True)
