from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(rows):
            total = 0
            prev = [0] * len(grid[0])
            for row in rows:
                curr = row[:]
                for j in range(1, len(row) - 1):
                    if row[j]:
                        curr[j] = min(prev[j - 1], prev[j], prev[j + 1]) + 1
                        total += curr[j] - 1
                prev = curr
            return total

        return count(grid) + count(reversed(grid))
