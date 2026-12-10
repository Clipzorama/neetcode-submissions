# time: O(n log n)
# space: O(n)

# sorted() alone uses timesort which at worse-case is O(n log n)

class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        expected = sorted(heights)

        counter = 0

        for i in range(len(heights)):
            if heights[i] != expected[i]:
                counter += 1
        

        return counter
        