class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        a = 0
        b = 0
        for i in range(2*n + 1):
            if i%2 == 0:
                a += i
            else:
                b += i
        
        while b != 0:
            a, b = b, a%b
        return a