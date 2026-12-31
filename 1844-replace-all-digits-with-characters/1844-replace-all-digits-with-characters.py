class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for i in range(0,len(s)):
            if s[i].isdigit():
                temp = ord(s[i-1])
                s[i] = chr((temp)+int(s[i]))
        s = "".join(s)
        return s