class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        Time: O(N) where N is len(nums) - linear pass construct a freq map of all the nums, then create and do another pass to put them all in their respectice frequency buckets, then another pass over the buckets from the back to get the top k freq elements (the no of buckets is capped by max freq which is capped by the no of elements in nums)
        Space: O(N) where N is len(nums) - freq map capped by unique numbers which can be N long, buckets capped by max freq which can be again N long, and in the buckets all unique nums stored, everything scales worst case accordingly with N
        '''
        hm = {}
        for n in nums:
            hm[n] = hm.get(n, 0) + 1
        
        buckets = [None] * (len(nums) + 1)
        for key, v in hm.items():
            if buckets[v] == None:
                buckets[v] = []
            buckets[v].append(key)
        
        res = []
        for i in range(len(buckets) - 1, -1, -1):
            b = buckets[i]
            if b is None:
                continue
            for n in b:
                res.append(n)
                if len(res) == k:
                    return res