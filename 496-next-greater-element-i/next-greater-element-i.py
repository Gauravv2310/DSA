class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        next_num={}
        stack=[]

        for num in reversed(nums2):
            while stack and stack[-1]<=num:
                stack.pop()
            if not stack:
                next_num[num]=-1
            else:
                next_num[num]=stack[-1]
            stack.append(num)

        return [next_num[num] for num in nums1]





