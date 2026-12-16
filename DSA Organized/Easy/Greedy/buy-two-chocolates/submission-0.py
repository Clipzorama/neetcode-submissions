class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()
        count = 0
        temp = money

        for p in prices:
            if money >= p and count != 2:
                count += 1
                money -= p
            else:
                break

        return money if count == 2 else temp