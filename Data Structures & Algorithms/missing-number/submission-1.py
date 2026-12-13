class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        remaining = len(nums)
        n = len(nums)

        for i in range (n):
            remaining ^= nums[i]
            remaining ^= i

        return remaining 


        



        