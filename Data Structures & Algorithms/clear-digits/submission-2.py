# time: O(n)
# space: O(n)


# this solution removes conditions and checks that are redundant
class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []

        # straight to the chase
        for char in s:
            if char.isdigit():
                stack.pop()
            else:
                stack.append(char)
        
        return "".join(stack)