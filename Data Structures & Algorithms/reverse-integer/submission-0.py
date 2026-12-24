class Solution:
    def reverse(self, x: int) -> int:
        isNegative = x < 0
        sx = str(abs(x))
        sres = ""

        for char in reversed(sx):
            sres += char
        
        res = int(sres)

        if res > 2**31 - 1:
            return 0
        
        if isNegative:
            res *= -1
        
        return res