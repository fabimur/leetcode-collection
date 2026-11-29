class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        best = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                current = nums[i] + nums[left] + nums[right]

                if abs(target - current) < abs(target - best):
                    best = current

                if current < target:
                    left += 1
                elif current > target:
                    right -= 1
                else:
                    return target

        return best