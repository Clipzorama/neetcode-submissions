# keep in mind that we dont care about the entire list being sorted but only the first two smallest
# prices of chocolate

# time: O(n)
# space: O(1)

class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        first = float("inf")
        second = float("inf")

        for p in prices:
            if p < first:
                # this way we are getting the first and second smallest value inside of an array
                second = first
                first = p
            # this is how we're finding the second smallest value. this elif is needed for this
            elif p < second:
                second = p
        
        total = first + second

        return money - total if total <= money else money
        