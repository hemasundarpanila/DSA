class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        mx=max(candies)
        res=[]
        for i in candies:
            if i+extraCandies>=mx:
                res.append(True)
            else:
                res.append(False)
        return res
















        # mx = max(candies)
        # res = []
        # for i in candies:
        #     if i + extraCandies >= mx:
        #         res.append(True)
        #     else:
        #         res.append(False)
        # return res
        