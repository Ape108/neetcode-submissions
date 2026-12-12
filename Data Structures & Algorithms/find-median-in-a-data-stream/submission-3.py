from heapq import heappush, heappop

class MedianFinder:

    def __init__(self):
        self.minHeap = []  # upper half (min at root)
        self.maxHeap = []  # lower half (negated max at root)

    def addNum(self, num: int) -> None:
        if not self.minHeap or num > self.minHeap[0]:
            heappush(self.minHeap, num)
        else:
            heappush(self.maxHeap, -num)

        if len(self.minHeap) - len(self.maxHeap) > 1:
            heappush(self.maxHeap, -heappop(self.minHeap))
        elif len(self.minHeap) - len(self.maxHeap) < -1:
            heappush(self.minHeap, -heappop(self.maxHeap))

    def findMedian(self) -> float:
        if len(self.minHeap) == len(self.maxHeap):
            return (self.minHeap[0] - self.maxHeap[0]) / 2
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        else:
            return -self.maxHeap[0]
        
        