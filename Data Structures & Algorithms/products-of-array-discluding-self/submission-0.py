class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = nums.count(0)
        if zero_count > 1:
            return [0] * len(nums)
        
        product = 1
        for num in nums:
            if num != 0:
                product *= num
        
        output = [0] * len(nums)
        for i in range(0, len(nums)):
            if zero_count == 1:
                output[i] = product if nums[i] == 0 else 0
            else:
                output[i] = product // nums[i]

        return output