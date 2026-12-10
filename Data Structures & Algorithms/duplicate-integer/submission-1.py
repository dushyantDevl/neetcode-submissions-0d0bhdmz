class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqueElement = set()
        for num in nums:
            if num in uniqueElement:
                return True
            uniqueElement.add(num)

        return False