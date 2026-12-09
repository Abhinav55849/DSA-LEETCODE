class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        no_delete = arr[0]
        one_delete = 0
        ans = arr[0]

        for i in range(1,len(arr)):
            num = arr[i]

            one_delete = max(no_delete,one_delete +num)
            no_delete = max(num,no_delete + num )
            ans = max(ans,no_delete,one_delete)
        return ans


        