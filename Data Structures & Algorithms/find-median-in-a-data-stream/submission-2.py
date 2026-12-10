class MedianFinder:
    # 2 heaps, max heap and min heap
    # keep track of length
    # first_half = max heap
    # second_half = min heap
    # findMedian; if len is odd, peek from first half


    # len(first) within +1 of len(second)

    # if diff in len == +1, pop to first, push -> return the max of first half
    # push to second 

    # if diff == 0, pop push from second, push to first

    def __init__(self):
        import heapq
        self.first = []
        self.second = []

    def addNum(self, num: int) -> None:
        if len(self.first) - len(self.second) == 1:
            heapq.heappush(self.first, -num)
            n = -heapq.heappop(self.first)
            heapq.heappush(self.second, n)
        elif len(self.first) - len(self.second) == 0:
            heapq.heappush(self.second, num)
            n = heapq.heappop(self.second)
            heapq.heappush(self.first, -n)

    def findMedian(self) -> float:
        if len(self.first) - len(self.second) == 1:
            return -self.first[0]
        else:
            return 1.0*(-self.first[0] + self.second[0]) / 2

        