class MedianFinder:

    def __init__(self):
        self.maxheap = []
        self.minheap = []
        self.size = 0

    def addNum(self, num: int) -> None:
        self.size += 1

        if self.maxheap and -self.maxheap[0] > num:
            heapq.heappush(self.maxheap, -num)
        elif self.minheap and self.maxheap[0] < num:
            heapq.heappush(self.minheap, num)
        else:
            heapq.heappush(self.maxheap, -num)

        # balancing them:
        if len(self.maxheap) - len(self.minheap) > 1:
            x = heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, -x)

        if len(self.minheap) > len(self.maxheap):
            x = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -x)

    def findMedian(self) -> float:
        if self.size % 2 == 0:
            return (-self.maxheap[0] + self.minheap[0]) / 2
        else:
            return -self.maxheap[0]

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
