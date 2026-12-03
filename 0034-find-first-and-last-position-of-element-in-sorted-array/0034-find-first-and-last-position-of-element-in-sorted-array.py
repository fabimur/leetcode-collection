class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(x: int) -> int:
            # first index with nums[i] >= x (len(nums) if none)
            low, high = 0, len(nums)
            while low < high:
                mid = low + (high - low) // 2
                if nums[mid] < x:
                    low = mid + 1
                else:
                    high = mid
            return low

        first = lower_bound(target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        last = lower_bound(target + 1) - 1
        return [first, last]