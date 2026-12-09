class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        odd=False
        len1=0
        for i in d.values():
            if i%2==0:
                len1+=i
            else:
                len1+=(i-1)
                odd=True
        if odd:
            len1+=1
        return len1






        # res = 0
        # for ch in set(s):
        #     count = s.count(ch)
        #     res += (count // 2) * 2
        # if res < len(s):
        #     res += 1
        # return res

        