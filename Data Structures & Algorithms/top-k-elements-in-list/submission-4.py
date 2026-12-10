class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # min heap
        
        # construct [(freq, elem), ..]
        import heapq
        heap, count = [], defaultdict(int)
        heapq.heapify(heap)
        for n in nums:
            count[n] += 1
        for key, val in count.items():
            heapq.heappush(heap, (val, key))
            while len(heap) > k:
                heapq.heappop(heap)
        return [key for val, key in heap]


        

        
