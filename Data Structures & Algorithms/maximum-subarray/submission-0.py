class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        neg = 0
        for num in nums:
            if num < 0:
                neg += 1
        
        if neg == len(nums):
            return max(nums)
        
        res = 0
        for num in nums:
            res += num
            if res < 0:
                res = 0

        return res