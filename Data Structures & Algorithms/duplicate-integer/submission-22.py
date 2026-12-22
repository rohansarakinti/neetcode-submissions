class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
        Time: O(N)
        Space: O(N)
        '''
        seen = set()
        for n in nums:
            if n in seen:
                return True
            else:
                seen.add(n)
        return False