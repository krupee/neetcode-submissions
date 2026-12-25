import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #given an integer array numms and an integer k, return the k most frequent elements within the array
        # want to use some sort of heap to keep track of number of occurences for each number that exits,
        #pop k times 
        #go thru and keep track of count for each number , put these values in a heap and pop k times 


        # go thru and keep track of occurences to then put in heap

        tracker = {}
        for num in nums:
            if num in tracker:
                tracker[num]+=1
            else:
                tracker[num]=1
        heap = [(-val,num) for num, val in tracker.items()]
        heapq.heapify(heap)
        result = []
        for i in range(k):
            result.append(heapq.heappop(heap)[1])
        return result