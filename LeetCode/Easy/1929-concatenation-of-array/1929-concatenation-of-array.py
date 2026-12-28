class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:

        # merge_array = []

        # for num in nums:
        #     merge_array.append(num)
            
        # for num in nums:
        #     merge_array.append(num)
        # return merge_array
        ans = nums.copy()
        ans.extend(nums)
        return ans