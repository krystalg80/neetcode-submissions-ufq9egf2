# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i,j]

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # lets create a seen to hold numbers we have already iterated by
        seen = {}
        # loop through
        for i, num in enumerate(nums):
            partner = target - num
            if partner in seen:
                # if partner is in seen then we return that with the current num we are on
                return [seen[partner], i]
                # since itll be no in first pass then we add the current number we are on to the seen!
            seen[num] = i