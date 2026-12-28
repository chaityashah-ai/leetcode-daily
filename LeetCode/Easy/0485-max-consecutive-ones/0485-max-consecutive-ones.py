class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:

        best = 0
        streak = 0

        for num in nums:
            if num == 1:
                streak += 1
            else:
                streak = 0
            if streak > best:
                best = streak
        return best
        