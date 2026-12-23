class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = prices[0]
        res = 0
        for p in prices:
            l = min(l , p)
            res = max(p - l, res)
        return res