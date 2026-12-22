class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
        Time: O(N) - linear traversal
        Space: O(N) - worst case no duplicates so all nums stored in set
        '''
        seen = set()
        for n in nums:
            if n in seen:
                return True
            else:
                seen.add(n)
        return False