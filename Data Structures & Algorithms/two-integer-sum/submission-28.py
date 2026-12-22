class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        Time: O(N) - traverse through nums once since for the 2nd number in the pair, the corresponding number should already be stored in the hashmap with its index
        Space: O(N) - have to keep track of nums stored with their matching index and available in O(1) look up time
        '''
        hm = {}
        for i in range(len(nums)):
            n = nums[i]
            if target - n in hm:
                return [hm[target - n], i]
            hm[n] = i
        