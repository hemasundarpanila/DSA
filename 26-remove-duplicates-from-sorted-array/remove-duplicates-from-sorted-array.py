class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        b=set(nums)
        nums.clear()
        for i in b:
            if i not in nums:
                nums.append(i)

        return nums.sort()

        # d={}
        # k=0
        # for i in nums:
        #     if i not in d:
        #         d[i]=1
        #         nums[k]=i
        #         k=k+1
        # return k

                

        # l=[]
        # for i in range(len(nums)):
        #     if nums[i]