class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        res = 0
        currSum = 0
        prefixSum = {0:1}
        for num in nums:
            currSum += num
            rem = currSum%k
            if rem < 0:
                rem = rem+k
            res += prefixSum.get(rem,0)
            prefixSum[rem] = 1+prefixSum.get(rem,0)
        return res

        