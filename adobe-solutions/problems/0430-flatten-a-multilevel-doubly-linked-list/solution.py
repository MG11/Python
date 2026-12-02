from __future__ import annotations

from typing import Optional


class Node:
    def __init__(
        self,
        val: int = 0,
        prev: Optional[Node] = None,
        next: Optional[Node] = None,
        child: Optional[Node] = None,
    ):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


class Solution:
    def flatten(self, head: Optional[Node]) -> Optional[Node]:
        if head is None:
            return None
        deferred = []
        current = head
        while current is not None:
            if current.child is not None:
                if current.next is not None:
                    deferred.append(current.next)
                current.next = current.child
                current.next.prev = current
                current.child = None
            elif current.next is None and deferred:
                current.next = deferred.pop()
                current.next.prev = current
            current = current.next
        return head
