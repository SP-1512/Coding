class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1
        j = 1
        for x in range(i, len(nums)):
            if nums[i] != nums[j-1]:
                nums[j] = nums[i]
                j += 1
            i += 1
        return j