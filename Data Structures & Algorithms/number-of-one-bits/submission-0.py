class Solution:
    def hammingWeight(self, n: int) -> int:
        numOfOnes = 0
        while n:
            if n & 1:
                numOfOnes += 1
            n >>= 1
        return numOfOnes