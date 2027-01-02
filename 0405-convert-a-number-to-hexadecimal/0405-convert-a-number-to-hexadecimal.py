class Solution:
    def toHex(self, num: int) -> str:
        ans = ""
        if num == 0:
            return "0"
        num = num & 0xFFFFFFFF
        while num != 0:
            remainder = num%16
            if remainder < 10:
                ans = ans + str(remainder)
            else:
                ans = ans + chr(ord('a') + remainder - 10)
            num = num // 16 
        return ans[::-1]