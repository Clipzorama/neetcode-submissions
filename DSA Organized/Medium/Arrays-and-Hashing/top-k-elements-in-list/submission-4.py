# doing this solution again just to solidify it

# - Time complexity: (O(n log n)

# - Space complexity: (O(n) - since sorted_nums is a single variable and it references 
# a list containing up to n elements.

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}


        # getting the frequency of all numbers
        for i in range(len(nums)):
            hashmap[nums[i]] = hashmap.get(nums[i], 0) + 1
        
        sorted_nums = sorted(hashmap, key=hashmap.get, reverse=True)

        return sorted_nums[:k]
        

        