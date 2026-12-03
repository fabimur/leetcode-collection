class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq  = defaultdict(int)
        longest = 0
        left = 0

        for right, c in enumerate(s):
            freq[c] += 1
            while (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1
            
            longest = max(longest, right - left + 1)

        return longest

        