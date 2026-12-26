class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s=0
        g=[]
        for i in range(len(nums)):
            s=s+nums[i]
            g.append(s)
        return g
