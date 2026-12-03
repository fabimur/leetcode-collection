class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        need = len(target)       # distinct chars required
        formed = 0               # distinct chars with current >= target
        current = Counter()

        best_len = float("inf")
        best_beg = 0
        left = 0

        for right, c in enumerate(s):
            if c in target:
                current[c] += 1
                if current[c] == target[c]:
                    formed += 1

            while formed == need:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_beg = left

                lc = s[left]
                if lc in target:
                    current[lc] -= 1
                    if current[lc] < target[lc]:
                        formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_beg:best_beg + best_len]