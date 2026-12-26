class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left_sum=[]
        l=0
        right_sum=[]
        r=0
        new=[]
        for i in range(0,len(nums)):
            left_sum.append(l)
            l=l+nums[i]
        for j in range(len(nums)-1,-1,-1):
            right_sum.append(r)
            r=r+nums[j]
        right_sum=right_sum[::-1]
        for k in range(len(nums)):
            p=left_sum[k]-right_sum[k]
            new.append(abs(p))
        return new



        