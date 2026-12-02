from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                
        for i, j in pairs:
            union(i, j)
            
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        res = list(s)
        for indices in components.values():
            chars = sorted([s[i] for i in indices])
            for i, char in zip(indices, chars):
                res[i] = char
                
        return "".join(res)
