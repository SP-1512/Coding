import math
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        if len(nums) <= 3:
            return math.prod(nums)
        else:
            n = len(nums)
            big1 = nums[n-1] * nums[n-2] * nums[n-3]
            big2 = nums[0] * nums[1] * nums[n-1]
            return big1 if big1>=big2 else big2