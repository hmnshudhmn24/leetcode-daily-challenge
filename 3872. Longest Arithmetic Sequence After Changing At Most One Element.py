from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        left[1] = 2
        right[n - 2] = 2

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1:
                total = nums[i + 1] - nums[i - 1]
                if total % 2 == 0:
                    d = total // 2
                    l = left[i - 1] if i > 1 and nums[i - 1] - nums[i - 2] == d else 1
                    r = right[i + 1] if i < n - 2 and nums[i + 2] - nums[i + 1] == d else 1
                    ans = max(ans, l + 1 + r)

        return ans
