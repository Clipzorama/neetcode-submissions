# time: O(n)
# space: O(n)


# very simple way to do this solution with the use of a hashset


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # len(nums) should always be of each number up to n so why not discards whats already in nums?
        storage = set(range(1, n + 1))

        for num in nums:
            if num in storage:
                storage.discard(num)
        
        # we return what was left in set since it would not be in nums. convert to list
        return list(storage)