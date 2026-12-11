class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total_sum = 0
        cur_max = 0
        max_sum  = nums[0]
        cur_min = 0
        min_sum = nums[0]
    
        for num in nums:
            cur_max = max(cur_max + num , num)
            max_sum = max(max_sum,cur_max)

            cur_min = min(cur_min+num,num)
            min_sum = min (min_sum ,cur_min)

            total_sum += num
        if max_sum < 0:
            return max_sum

        return max(max_sum, total_sum-min_sum)
        