# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        heap = []
        for (index, node) in enumerate(lists):
            if node:
                heapq.heappush(heap, [node.val, index])
        
        ans = ListNode()
        temp = ans
        while len(heap):
            val, index = heapq.heappop(heap)
            ans.next = lists[index]
            ans = ans.next
            nextNode = lists[index].next
            lists[index] = nextNode
            if nextNode:
                heapq.heappush(heap, [nextNode.val, index])
        return temp.next
