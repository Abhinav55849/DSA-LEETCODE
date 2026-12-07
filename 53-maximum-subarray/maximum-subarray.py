class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        i = 0
        bestending = nums[0]
        ans = nums[0]
        for i in range(1,len(nums)):
            b1 = bestending + nums[i]
            b2 = nums[i]
            
            bestending = max(b1,b2)
            ans = max(ans,bestending)
        return ans
        