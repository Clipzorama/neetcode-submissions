from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:

        d = deque()
        time = 0

        for i in range(len(tickets)):
            d.append(i)
        
        while tickets:
            time += 1
            cur = d.popleft()
            tickets[cur] -= 1

            if tickets[cur] == 0:
                if cur == k:
                    return time
            
            else:
                d.append(cur)
        
        return time


        