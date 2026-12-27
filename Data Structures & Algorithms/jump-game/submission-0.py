class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        maxIndexReach = 0

        for i in range(n):
            ## we're checking from every index how far we can go but since it's a for loop and will going
            ## to check each index in nums anyway we've to stop before we identify, according to max jump
            ## values it can't jump further and return False
            if i > maxIndexReach:
                return False

            # Greedy, bcoz we're checking for max jump from each position
            maxIndexReach = max(maxIndexReach, i + nums[i])

        return True