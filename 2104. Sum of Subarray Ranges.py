class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_of_max():
            left = [0] * n
            right = [0] * n
            stack = []
            for i in range(n):
                while stack and nums[stack[-1]] <= nums[i]:
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)
                stack.append(i)
            stack = []
            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] < nums[i]:
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i
                stack.append(i)
            return sum(nums[i] * left[i] * right[i] for i in range(n))

        total_max = sum_of_max()
        nums = [-x for x in nums]
        total_min = -sum_of_max()
        return total_max - total_min
