class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:

        total = 0
        board = []
        for num in nums:
            total = total + num
            board.append(total)
        
        return board
        