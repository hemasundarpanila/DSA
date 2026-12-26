class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        al=0
        maxi=0
        for i in range(len(gain)):
            al=al+gain[i]
            # maxi=max(maxi,al)
            if al>maxi:
                maxi=al
        return maxi    

        