class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []

        for i in range(len(s)):

            if stack and s[i].isdigit():
                stack.pop()
            
            if not s[i].isdigit():
                stack.append(s[i])
            else:
                continue

        return "".join(stack) if stack else ""