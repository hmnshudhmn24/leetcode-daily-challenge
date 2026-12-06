from collections import defaultdict, deque

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        in_degree, out_degree = defaultdict(int), defaultdict(int)
        
        # Build Graph
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        # Find Start Node
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
        
        # Hierholzer's Algorithm
        path = []
        def dfs(u):
            while adj[u]:
                v = adj[u].pop()
                dfs(v)
            path.append(u)
            
        dfs(start_node)
        path = path[::-1] # Reverse to get correct order
        
        return [[path[i], path[i+1]] for i in range(len(path) - 1)]
