class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        best = 1

        def expand(l: int, r: int) -> None:
            nonlocal start, best
            
            while(l >= 0 and r < len(s) and s[l] == s[r]):
                l -= 1
                r += 1

            if best < (r - l +1) - 2:
                best = (r - l +1) - 2
                start = l + 1
        
        for i in range(len(s)):
            expand(i,i)
            expand(i, i+1)

        return s[start:start+best]
        
