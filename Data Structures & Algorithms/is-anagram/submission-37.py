class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        Time: O(N) where N is length of string s - have to iterate through string to gather frequencies of all characters, can do in one pass cuz lengths of s and t have to be same (otherwise not anagrams) so can j loop over both of them at once
        Space: O(1)/constant since max 26 characters in lowercase english alphabet and store 2 freq maps always  
        '''
        if len(s) != len(t):
            return False
        freqs, freqt = {}, {}
        for i in range(len(s)):
            cs, ct = s[i], t[i]
            freqs[cs] = freqs.get(cs, 0) + 1
            freqt[ct] = freqt.get(ct, 0) + 1
        return freqs == freqt