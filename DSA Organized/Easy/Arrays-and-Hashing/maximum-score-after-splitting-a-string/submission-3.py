# time: O(n)
# space: O(1)

class Solution:
    def maxScore(self, s: str) -> int:
        # s.count() - counts how many occurences of "1" is in the string
        ones = s.count("1")
        zeros = 0
        maxScore = 0

        for i in range(len(s) - 1):
            # whenever the left side comes across "1", we decrement 1 and increase one if s[i] == "0"
            if s[i] == "0":
                zeros += 1
            
            else:
                ones -= 1
            
            maxScore = max(maxScore, ones + zeros)
        
        return maxScore
        