class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        minJumps = l = r = 0

        while r < n-1:
            farthestJump = 0
            for i in range(l, r+1):
                farthestJump = max(i + nums[i], farthestJump)

            # 
            l = r+1
            r = farthestJump
            minJumps += 1

        return minJumps