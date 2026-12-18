
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        
        # maps each element into a string
        nums = list(map(str, nums))



        # Sort the strings in descending lexicographical order.
        # Repeat each string 10 times as a comparison key to correctly
        # handle numbers with matching prefixes, such as "3" and "30".

        nums.sort(key=lambda x: x * 10, reverse=True)

        return "0" if nums[0] == "0" else "".join(nums)
        