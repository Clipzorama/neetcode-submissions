class Solution:
    def repeatedCharacter(self, s: str) -> str:
        setter = set()

    
        for char in s:
            if char in setter:
                return char
            else:
                setter.add(char)
        


        return -1 