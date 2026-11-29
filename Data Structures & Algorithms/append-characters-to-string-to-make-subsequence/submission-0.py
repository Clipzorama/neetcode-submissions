# Time: O(n), where n = len(s)
# Space: O(1)

class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        
        # initializing both pointers at 0
        i, j = 0, 0

        while i < len(s) and j < len(t):
            
            # if they're the same, we increment them both
            if s[i] == t[j]:
                i += 1
                j += 1
            else:
                # else, we implement s pointer alone
                i += 1
        
        # whatever the difference is, is the number of insertions that would be needed to make t 
        # a subsequence of s
        return len(t) - j
        