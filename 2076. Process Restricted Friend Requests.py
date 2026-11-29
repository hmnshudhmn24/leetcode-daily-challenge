class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        
        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]
        
        res = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            if root_u == root_v:
                res.append(True)
                continue
            
            # Check if merging root_u and root_v violates any restriction
            can_merge = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                
                # If one root is root_x and the other is root_y, it's a violation
                if (root_u == root_x and root_v == root_y) or \
                   (root_u == root_y and root_v == root_x):
                    can_merge = False
                    break
            
            if can_merge:
                parent[root_u] = root_v
                res.append(True)
            else:
                res.append(False)
                
        return res
