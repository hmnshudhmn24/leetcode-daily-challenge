import collections

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign unique IDs to items with no group (-1)
        # We start assigning from m
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        # 2. Build Graphs and Indegrees
        item_adj = collections.defaultdict(list)
        group_adj = collections.defaultdict(list)
        item_indegree = [0] * n
        group_indegree = [0] * m
        
        for u in range(n):
            for v in beforeItems[u]: # v -> u (v comes before u)
                # Item dependency
                item_adj[v].append(u)
                item_indegree[u] += 1
                
                # Group dependency (only if groups differ)
                if group[u] != group[v]:
                    group_adj[group[v]].append(group[u])
                    group_indegree[group[u]] += 1
                    
        # 3. Topological Sort Function (Kahn's Algo)
        def topo_sort(nodes, adj, indegree):
            queue = collections.deque([i for i in nodes if indegree[i] == 0])
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(nodes) else []

        # 4. Sort Items and Groups
        item_order = topo_sort(range(n), item_adj, item_indegree)
        group_order = topo_sort(range(m), group_adj, group_indegree)
        
        if not item_order or not group_order:
            return []
            
        # 5. Combine Results
        # Group items by their group ID, preserving the item_order
        groups_to_items = collections.defaultdict(list)
        for item in item_order:
            groups_to_items[group[item]].append(item)
            
        result = []
        for grp in group_order:
            result.extend(groups_to_items[grp])
            
        return result
