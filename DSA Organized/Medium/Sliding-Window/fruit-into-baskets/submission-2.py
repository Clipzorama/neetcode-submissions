# It is not O(n * m) because the inner while loop does not reset on each step of the outer for loop.

# time: O(n)
# space: O(1)

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        hashmap = {}
        maxF = 0
        left = 0

        for right in range(len(fruits)):
            hashmap[fruits[right]] = hashmap.get(fruits[right], 0) + 1

            while len(hashmap) > 2:
                hashmap[fruits[left]] -= 1

                if hashmap[fruits[left]] == 0:
                    del hashmap[fruits[left]]
                
                left += 1
            
            # right - left + 1 --> length of the window
            maxF = max(maxF, right - left + 1)
            
        return maxF