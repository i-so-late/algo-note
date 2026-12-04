class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        minP = 10000
        for i in prices:
            minP = min(i, minP)
            res = max(i - minP, res)
        return res
