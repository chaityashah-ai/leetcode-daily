class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        best  = 0

        for customer in accounts:
            total = 0
            for money in customer:
                total = total + money
            if total > best:
                best = total
        return best
        