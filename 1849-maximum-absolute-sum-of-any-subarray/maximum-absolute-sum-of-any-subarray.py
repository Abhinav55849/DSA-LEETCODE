class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        i=0
        bestending1 = nums[0]
        ans1 = nums[0]
        bestending2 = nums[0]
        ans2 = nums[0]
        for i in range(1,len(nums)):
            b1 = bestending1 + nums[i]
            b2 = bestending2 + nums[i]
            b3 = nums[i]
            bestending1 = max(b1,b3)
            bestending2 = min(b2,b3)
            ans1 = max(ans1,bestending1)
            ans2 = min(ans2,bestending2)

        return max(abs(ans1),abs(ans2))

        