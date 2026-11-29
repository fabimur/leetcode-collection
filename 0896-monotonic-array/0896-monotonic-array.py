class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        i = 0
        n = len(nums) - 1
    
        if nums[i] < nums[n]:
            for i in range(n):
                if nums[i] > nums[i+1]:
                    return False
        else:
            for i in range(n):
                if nums[i] < nums[i+1]:
                    return False
        return True