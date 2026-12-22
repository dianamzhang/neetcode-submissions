class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num = 0
        for i in range(0, len(digits)):
            num += int(digits[i] * math.pow(10, len(digits) - 1 - i))
        num += 1
        nums = str(num)

        newNum = [0] * len(nums)
        for i in range(0, len(newNum)):
            newNum[i] = int(nums[i])

        return newNum
        