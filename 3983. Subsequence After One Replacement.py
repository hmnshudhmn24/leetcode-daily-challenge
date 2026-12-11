class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        a = 0
        b = 0
        for ch in t:
            b = max(a + 1, b + 1 if b < n and ch == s[b] else b)
            if a < n and ch == s[a]:
                a += 1
        return b >= n
