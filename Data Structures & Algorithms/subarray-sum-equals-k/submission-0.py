# time: O(n)
# space: O(n)

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curSum = diff = 0
        res = 0
        prefixSum = {0 : 1}

        for num in nums:
            curSum += num
            diff = curSum - k

            res += prefixSum.get(diff, 0)
            prefixSum[curSum] = prefixSum.get(curSum, 0) + 1
        
        return res