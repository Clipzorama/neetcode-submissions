# its easy to handle the closing parenthesis. for the opening parenthesis and if there is extra, 
# its better to work from the end so we will eventually need to reverse the array

# time: O(n)
# space: O(n)

class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        res = []
        cnt = 0

        # this takes out any excessive closing parenthesis (easy fix)
        for c in s:

            if c == "(":
                cnt += 1
                res.append(c)
            elif c == ")" and cnt > 0:
                cnt -= 1
                res.append(c)
            elif c != ")":
                res.append(c)
        
        # now time to take out excessive parenthesis (starting from the end) --> so we have to reverse 
        # the string and decrement cnt

        filtered = []

        for c in res[::-1]:
            if c == "(" and cnt > 0:
                cnt -= 1
            else:
                filtered.append(c)
        
        return "".join(filtered[::-1])
        