# time: O(n)
# space: O(n)

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:

        hashmap = {}
        k = 10
        res = []

        # we're getting a size 10 window in each iteration and checking if there is any duplicates
        for i in range(len(s) - k + 1):
            cur = s[i : i + k]
            hashmap[cur] = hashmap.get(cur, 0) + 1
            # if there is at least one, then append it to the list
            if hashmap[cur] == 2:
                res.append(cur)
        
        # either way, we return the list if empty or if it contains duplicates
        return res
