class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 2
        j = 2
        for x in range(i, len(nums)):
            if nums[i] != nums[j-2]:
                nums[j] = nums[i]
                j += 1
            i += 1
        return j