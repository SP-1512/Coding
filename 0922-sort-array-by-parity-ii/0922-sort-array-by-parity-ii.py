class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        i = 0
        j = 1
        while i < len(nums)-1 and j< len(nums):
            if i%2 == 0 and nums[i]%2 == 0:
                i += 2
            elif j%2 == 1 and nums[j]%2 == 1:
                j += 2
            else:
                nums[i], nums[j] = nums[j],nums[i]
                i += 2
                j += 2
        return nums