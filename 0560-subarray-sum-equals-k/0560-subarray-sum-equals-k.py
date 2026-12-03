class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts = defaultdict(int)
        prefix = 0
        result = 0
        counts[0] = 1

        for n in nums:
            prefix += n
            result += counts[prefix-k]
            counts[prefix] += 1

        return result