import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(a, bc)
        
        left, right = 1, 2 * 10**9
        
        while left < right:
            mid = left + (right - left) // 2
            
            count = (mid // a) + (mid // b) + (mid // c) \
                    - (mid // ab) - (mid // bc) - (mid // ac) \
                    + (mid // abc)
            
            if count >= n:
                right = mid
            else:
                left = mid + 1
                
        return left
