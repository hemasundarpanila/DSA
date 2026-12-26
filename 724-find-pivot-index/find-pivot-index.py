class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total=sum(nums)
        left_sum=0
        for i in range(len(nums)):
            right_sum=total-left_sum-nums[i]
            if left_sum==right_sum:
                return i
            left_sum+=nums[i] 
        return -1       
        # s=0
        # s1=0
        # s2=0
        # for i in range(len(nums)):
        #     s1=s1+sum(nums[0:i])
        #     s2=s2+sum(nums[i+1:len(nums)])
        #     if s1==s2:
        #         return i
        # return -1
        