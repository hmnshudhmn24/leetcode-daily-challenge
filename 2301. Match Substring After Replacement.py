from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = defaultdict(set)
        for old, new in mappings:
            m[old].add(new)
        
        n, k = len(s), len(sub)
        for i in range(n - k + 1):
            for j in range(k):
                if s[i + j] != sub[j] and s[i + j] not in m[sub[j]]:
                    break
            else:
                return True
        return False
