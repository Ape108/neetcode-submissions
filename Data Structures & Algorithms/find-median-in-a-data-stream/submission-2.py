from heapq import heappush, heappop
class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if not self.minHeap or num > self.minHeap[0]:
            heappush(self.minHeap, num)
        else:
            heappush(self.maxHeap, -num)
        
        if len(self.minHeap) - len(self.maxHeap) > 1:
            elem = heappop(self.minHeap)
            heappush(self.maxHeap, -elem)
        elif len(self.minHeap) - len(self.maxHeap) < -1:
            elem = -heappop(self.maxHeap)
            heappush(self.minHeap, elem)
        
    def findMedian(self) -> float:
        if len(self.minHeap) == len(self.maxHeap):
            # maxHeap values are negative
            return (self.minHeap[0] + -self.maxHeap[0])/2
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        else:
            return -self.maxHeap[0]
        
        