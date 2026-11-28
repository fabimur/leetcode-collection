class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = defaultdict(int)
        num_letters = len(s)
        result = 0


        for char in s:
            freq[char] += 1

        for char in s:
            if freq[char] >= 2:
                freq[char] -= 2
                result += 2
        
        return result + 1 if result < len(s) else result

        
        