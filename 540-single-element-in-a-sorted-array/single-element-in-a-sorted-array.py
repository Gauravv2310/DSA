class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        n=len(nums)
        
        if n==1 or nums[0]!=nums[1]:
            return nums[0]
        elif nums[n-1]!=nums[n-2]:
            return nums[n-1]
        a=nums[0]
        for i in range(1,n):
            a=a^nums[i]

        return a

        