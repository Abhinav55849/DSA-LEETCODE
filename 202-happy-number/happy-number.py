class Solution:
    def isHappy(self, n: int) -> bool:
        def next_num(num:int) -> int:
            total = 0
            while num >0:
                d = num %10
                total += d*d
                num = num//10
            return total 

        slow = fast = n
        while fast != 1:
            slow = next_num(slow)
            fast = next_num(next_num(fast))
            if slow == fast and slow != 1:
                return False

        return True
        