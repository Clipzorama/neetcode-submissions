# O(n) in both complexities

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # doing again for practice

        stack = []

        result = [0] * len(temperatures)

        for i in range(len(temperatures)):

            while stack and temperatures[stack[-1]] < temperatures[i]:
                prev = stack.pop()

                result[prev] = i - prev
            
            stack.append(i)
        

        return result
        