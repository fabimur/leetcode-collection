class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        seen = set()
        remainder = 0

        for num in nums:
            previous = remainder
            remainder = (remainder + num) % k

            if remainder in seen:
                return True

            seen.add(previous)

        return False