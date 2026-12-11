class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        while low < high:
            mid = (low + high) // 2
            day = 1
            total = 0
            for i in weights:
                if total + i > mid:
                    day += 1
                    total = i
                else:
                    total += i
            if day > days:
                low = mid + 1
            else:
                high = mid
        return low
        