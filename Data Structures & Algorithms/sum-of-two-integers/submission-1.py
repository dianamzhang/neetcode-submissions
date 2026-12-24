class Solution:
    def getSum(self, a: int, b: int) -> int:
        result = 0
        carry = 0
        for i in range(0, 32):
            bitA = (a >> i) & 1
            bitB = (b >> i) & 1

            currentBit = bitA ^ bitB ^ carry

            if currentBit:
                result |= (1 << i)

            carry = (bitA & bitB) | (bitA & carry) | (bitB & carry)
        if result > 0x7FFFFFFF:
            result = ~(result ^ (0xFFFFFFFF))

        return result
