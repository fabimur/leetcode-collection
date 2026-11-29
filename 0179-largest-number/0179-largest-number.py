class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        def compare(a: str, b: str) -> int:
            ab = a + b
            ba = b + a

            if ab > ba:
                return -1
            if ab < ba:
                return 1
            return 0

        numbers = [str(num) for num in nums]
        numbers.sort(key = cmp_to_key(compare))

        if numbers [0] == "0":
            return "0"


        return "".join(numbers)