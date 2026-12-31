class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        n = n ** 2
        if n*w <= maxWeight:
            return n
        else:
            return maxWeight//w