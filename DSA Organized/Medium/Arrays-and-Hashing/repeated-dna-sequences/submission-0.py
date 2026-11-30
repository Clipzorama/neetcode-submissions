class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:

        hashmap = {}
        k = 10
        res = []

        for i in range(len(s) - k + 1):
            cur = s[i : i + k]
            hashmap[cur] = hashmap.get(cur, 0) + 1
            if hashmap[cur] == 2:
                res.append(cur)
        
        return res
