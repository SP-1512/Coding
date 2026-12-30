class Solution:
    def minElement(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            ans = 0
            while nums[i]!=0:
                ans += nums[i]%10
                nums[i] //= 10
            nums[i] = ans
        return min(nums)
            