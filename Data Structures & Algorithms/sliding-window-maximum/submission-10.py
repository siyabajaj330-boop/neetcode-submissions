class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        # Brute force: 
        # slide the window yourself, keeping a running max 
        # and a running result list

        res = []

        # O(n)
        l = 0
        nextIndex = l
        r = l + k - 1


        # l = 5, r = 7, nextIndex = 5, res = [2, 2, 4, 4, 6], heap = []

        heap = []
        while (l <= (len(nums) - k)):     
            heapq.heappush_max(heap, (nums[nextIndex], nextIndex))

            if (nextIndex == r):
                val, valIndex = heap[0]
                while heap[0][1] < l:
                    heapq.heappop_max(heap)
                res.append(heap[0][0])
                l += 1
                r = l + k - 1

            nextIndex += 1      

        return res

            


           

        