class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        t = x
        t1 = 0
        while t != 0:
            t1 += t%10
            t //= 10
        if x%t1 == 0:
            return t1
        else:
            return -1