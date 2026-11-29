class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        slow = 0
        
        for fast in range(len(nums)):
            if nums[fast] % 2 == 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                fast += 1
                slow += 1

        return nums
        