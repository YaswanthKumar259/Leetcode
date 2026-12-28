import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_map = {}

        # Step 1: Calculate frequency
        for i in nums:
            if i in freq_map:
                freq_map[i] += 1
            else:
                freq_map[i] = 1

        # Step 2: Maintain a Min Heap of size k
        heap = []

        for num, freq in freq_map.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, num))
            elif freq > heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, (freq, num))

        # Step 3: Extract elements
        return [num for freq, num in heap]