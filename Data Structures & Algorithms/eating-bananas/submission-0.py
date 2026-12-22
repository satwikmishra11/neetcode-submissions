class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        
        while lo < hi:
            mid = (lo + hi) // 2
            hours = sum((p + mid - 1) // mid for p in piles)
            
            if hours <= h:
                hi = mid          # mid is feasible, try smaller
            else:
                lo = mid + 1      # mid too slow, need faster
        
        return lo

        