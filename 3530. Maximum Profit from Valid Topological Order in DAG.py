from typing import List
import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        dp = np.full(1 << n, -1, dtype=np.int64)
        dp[0] = 0
        layer = np.array([0], dtype=np.int64)

        for k in range(1, n + 1):
            nxt = []
            for i in range(n):
                bit = 1 << i
                masks = layer[(layer & (bit | pre[i])) == pre[i]]
                if masks.size:
                    targets = masks | bit
                    nxt.append(targets[dp[targets] < 0])
                    dp[targets] = np.maximum(dp[targets], dp[masks] + score[i] * k)
            layer = np.concatenate(nxt)

        return int(dp[-1])
