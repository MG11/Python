# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        start = ListNode()
        p1 = list1
        p2 = list2

        temp = start
        while p1 and p2:
            if p1.val < p2.val:
                start.next = p1
                p1 = p1.next
            else:
                start.next = p2
                p2 = p2.next
            start = start.next
        start.next = p1 if p1 else p2
        return temp.next
