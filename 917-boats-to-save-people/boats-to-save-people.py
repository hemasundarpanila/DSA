class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        l=0
        r=len(people)-1
        boat=0
        people.sort()
        while l<=r:
            if people[l]+people[r]<=limit:
                l=l+1
            r=r-1
            boat+=1
        return boat










        # l=0
        # r=len(people)-1
        # boat=0
        # people.sort()
        # while l<=r:
        #     if people[r]+people[l]<=limit:
        #         l+=1
        #     r-=1
        #     boat+=1
        # return boat
        