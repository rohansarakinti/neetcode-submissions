class Solution:
    def isValid(self, s: str) -> bool:
        '''
        Time: O(N) where N is len(s) - need to process every character in s once
        Space: O(N) where N is len(s) - need to store opening parentheses in a stack, worst case can be N long if no closing parentheses
        '''
        dic = {
            '(' : ')',
            '{' : '}',
            '[' : ']',
        }
        stack = []
        for c in s:
            if c in dic:
                stack.append(c)
            else:
                if stack and c == dic[stack[-1]]:
                    stack.pop()
                else:
                    return False
        if len(stack) > 0:
            return False
        return True
