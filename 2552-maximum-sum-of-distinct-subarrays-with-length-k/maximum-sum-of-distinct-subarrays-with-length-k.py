class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        # s=[]
        # max1=0
        # for i in nums:
        #     if i not in s:
        #         s.append(i)
        # for j in range(len(s)):
        #     for g in range(j,len(s)):
        #         s1=s[j:g+1]
        #         if k==len(s1):
        #             s2=sum(s1)
        #             if max1<s2:
        #                 max1=s2
        # return max1


        le=r=sum=max=0
        d={}
        while(r<len(nums)):
            sum+=nums[r]
            d[nums[r]]=d.get(nums[r],0)+1
            if r-le+1==k:
                if len(d)==k:
                    if sum>max:
                        max=sum
                sum-=nums[le]
                d[nums[le]]=d.get(nums[le])-1
                if d[nums[le]]==0:
                    d.pop(nums[le])
                le=le+1
            r=r+1
        return max