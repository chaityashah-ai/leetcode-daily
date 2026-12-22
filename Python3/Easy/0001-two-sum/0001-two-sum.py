class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        seen = {}
        for i in range(len(nums)):
            num = nums[i]
            partner = target - num
            
            if partner in seen:
                return [seen[partner], i]
            seen[nums[i]] = i
        