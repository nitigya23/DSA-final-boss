#kth largest element of the array
import heapq
def kthLargestElement(nums,k):
    min_heap=[]
    for num in nums:
        heapq.heappush(min_heap,num)
        if len(min_heap)>k:
            heapq.heappop(min_heap)
    
    return min_heap[0]
nums=[3,2,1,5,6,4]
print(kthLargestElement(nums,2))
