class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minending = nums[0]
        maxending = nums[0]
        res = nums[0]
        for i in range(1,len(nums)):
            v1 = nums[i]
            v2 =  minending*nums[i]
            v3 = maxending*nums[i]
            minending = min(v1,v2,v3)
            maxending =  max(v1,v2,v3)

            res = max(res,minending,maxending)
        return res
        