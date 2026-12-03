class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        longest = 0

        for n in seen:
            current = 1
            if n-1 in seen:
                continue
                
            while n+1 in seen:
                n = n+1
                current+=1
            longest = max(longest, current)

        return longest
        