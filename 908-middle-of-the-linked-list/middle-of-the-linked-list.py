# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp = head
        n = 0

        while temp is not None:
            n +=1
            temp = temp.next
        temp = head
        for i in range(0,n//2):
            temp = temp.next
        return temp

        