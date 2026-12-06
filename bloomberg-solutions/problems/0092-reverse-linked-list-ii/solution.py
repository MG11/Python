class Solution:
    def reverseBetween(self, head, left: int, right: int):
        dummy = ListNode(0, head)
        before = dummy
        for _ in range(left - 1):
            before = before.next
        first = before.next
        for _ in range(right - left):
            moving = first.next
            first.next = moving.next
            moving.next = before.next
            before.next = moving
        return dummy.next
