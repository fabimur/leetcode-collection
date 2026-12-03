class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        total = 0
        result = 0
        counts = defaultdict(int)
        counts[0] = 1

        for i, n in enumerate(nums):
            total = (total + n) % k
            if total in counts:
                result += counts[total]
            counts[total] += 1

        return result