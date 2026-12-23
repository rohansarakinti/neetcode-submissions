class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        Time: O(N * K) where N is len(strs) and K is the average length of strings in strs - have to go through each string and construct a frequency map for it, and in total there are N strings, and on average constructing the freq arrs would be the average length of strings in strs
        Space: O(N) where N is len(strs), a frequency arr is needed for each string and there are N strings, each freq arr is max 26 chars long since only lowercase english alphabet used
        '''
        hm = {}
        for s in strs:
            arr = [0] * 26
            for c in s:
                arr[ord(c)-ord('a')]+=1
            arr = tuple(arr) 
            if arr not in hm:
                hm[arr] = []
            hm[arr].append(s)
        
        return [i for i in hm.values()]