class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        result = 0
        current = 0

        for n in nums:
            if n == 1:
                current += 1
                result = max(result, current)
            else:
                current = 0

        return result
        