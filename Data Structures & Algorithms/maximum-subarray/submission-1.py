class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        currSum = 0 # calculate running sum while traversing nums

        for num in nums:
            ## discard the subarray sum which result in -ve total sum, otherwise each +ve no. will going
            ## to increase sum anyway
            if currSum < 0:
                currSum = 0
            
            ## update the currSum after checking for negative total so that it'll include each -ve no. too
            ## so that in case of all -ve numbers `res` will be just max of all those -ve numbers
            currSum += num
            res = max(res, currSum)

        return res