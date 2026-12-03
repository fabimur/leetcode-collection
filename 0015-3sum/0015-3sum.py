class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)
        result = set()

        for i in range(len(nums) - 2):
            a = nums[i]
            left = i + 1
            right = len(nums) - 1
            while left < right:
                b = nums[left]
                c = nums[right]
                number = a + b + c

                if number > 0:
                    right -= 1
                elif number < 0:
                    left += 1
                else:
                    result.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -=1

        return list(result)   
        