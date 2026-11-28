class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        freq = defaultdict(int)

        for char in s:
            freq[char] += 1

        for char in t:
            if freq[char] == 0:
                return char

            freq[char] -= 1