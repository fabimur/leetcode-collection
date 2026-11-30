class Solution:
    def nextGreaterElement( self, nums1: list[int], nums2: list[int]) -> list[int]:

        stack = [] 
        next_greater = {}

        for n2 in nums2:
            while stack and stack[-1] < n2:
                next_greater[stack[-1]] = n2 
                stack.pop()
            stack.append(n2)

        result = []
        for n1 in nums1:
            if n1 in next_greater:
                result.append(next_greater[n1])
            else:
                result.append(-1)

        return result

