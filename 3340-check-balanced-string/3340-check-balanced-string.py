class Solution:
    def isBalanced(self, num: str) -> bool:
        es = 0
        os = 0
        for i in range(0,len(num)):
            if i%2 == 0:
                es += int(num[i])
            else:
                os += int(num[i])
        return es == os