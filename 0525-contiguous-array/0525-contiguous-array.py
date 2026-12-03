class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_seen = {0: -1}   # prefix sum 0 "before" index 0
        total = 0
        result = 0

        for i, n in enumerate(nums):
            total += 1 if n == 1 else -1

            if total in first_seen:
                result = max(result, i - first_seen[total])
            else:
                first_seen[total] = i

        return result