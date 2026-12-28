class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:

        result = []

        best = candies[0]

        for candy in candies:
            if candy > best:
                best = candy

        for candy in candies:
            if candy + extraCandies >= best:
                result.append(True)
            else:
                result.append(False)

        return result  