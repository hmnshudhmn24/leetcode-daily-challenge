class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = b = 0
        for x in nums:
            x = abs(x)
            if x > a:
                a, b = x, a
            elif x > b:
                b = x
        return a * b * 100000
