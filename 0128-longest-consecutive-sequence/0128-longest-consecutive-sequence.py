class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = defaultdict(bool)
        longest = 0

        for n in nums:
            seen[n] = True
        
        for n in seen:
            if n-1 not in seen:
                current = 1
                while n+1 in seen:
                    current += 1
                    n = n+1
                longest = max(longest, current)

        return longest
