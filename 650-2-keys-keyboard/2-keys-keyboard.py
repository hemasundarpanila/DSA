class Solution:
    def minSteps(self, n: int) -> int:
        step=0
        d=2
        while n>1:
            while n%d==0:
                step+=d
                n=n//d
            d=d+1
        return step
        