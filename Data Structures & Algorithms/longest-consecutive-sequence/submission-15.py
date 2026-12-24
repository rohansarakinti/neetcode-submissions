class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        Time: O(N) where N is len(nums) - each nums processed twice, once to store in set and another time to count the consecutive sequence its related to
        Space: O(N) where N is len(nums) - all nums stored in set, worst case all nums are unique
        '''
        hs = set()
        for n in nums:
            hs.add(n)

        res = 0
        for n in hs:
            if n + 1 in hs:
                continue
            curr = 1
            while n - 1 in hs:
                curr += 1
                n -= 1
            res = max(res, curr)

        return res