class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
            i = 0
            j = 1
            while i < len(nums) and j < len(nums):
                if nums[i]%2 == 0 and i<j:
                    i += 1
                elif nums[j]%2 == 1:
                    j += 1
                elif nums[j]%2 == 0:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                    j +=1
            return nums