class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        current = 0
        longest = 0

        left = 0
        for right, c in enumerate(s):
            current += 1

            if c in seen:
                left = max(left, seen[c] + 1)

            current = right - left + 1
            seen[c] = right
            longest = max(longest, current)
        
        return longest

    