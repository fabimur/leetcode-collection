class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return max(nums)

        def rob_line(start: int, end: int) -> int:
            length = end - start + 1
            dp = [0] * length
            dp[0] = nums[start]
            dp[1] = max(nums[start], nums[start + 1])

            for i in range(2, length):
                dp[i] = max(dp[i-1], dp[i-2] + nums[start + i])

            return dp[length - 1]

        return max(rob_line(0, n - 2), rob_line(1, n - 1))