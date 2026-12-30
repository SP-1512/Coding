class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        nums = set(nums)
        nums = list(nums)
        nums.sort()
        nums = nums[::-1]
        ans = 0
        ll = []
        if len(nums) < k:
            return nums
        else:
            for i in range(k):
                ll.append(nums[i])
        return ll