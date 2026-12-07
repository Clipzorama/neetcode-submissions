class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minimum_length = min(strs, key=len)
        res = ""


        for i in range(len(minimum_length)):

            for char in strs:
                if char[i] != minimum_length[i]:
                    return res
            
            res += minimum_length[i]
        
        return res
        