class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {val: i for i, val in enumerate(nums)}
        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx
        return nums
