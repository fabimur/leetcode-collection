class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        best = nums[0]
        prefix = suffix = 1
        n = len(nums)
        for i in range(n):
            prefix = (prefix or 1) * nums[i]
            suffix = (suffix or 1) * nums[n - 1 - i]
            best = max(best, prefix, suffix)
        return best
            
