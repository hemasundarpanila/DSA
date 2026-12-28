class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        total=sum(cardPoints[:k])
        ans=total
        for i in range(k):
            total-=cardPoints[k-1-i]
            total+=cardPoints[len(cardPoints)-1-i]
            ans=max(total,ans)
        return ans
        