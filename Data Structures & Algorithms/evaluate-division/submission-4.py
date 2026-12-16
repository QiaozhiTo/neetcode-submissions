class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for i, eq in enumerate(equations):
            a, b = eq
            adj[a].append((b, values[i]))
            adj[b].append((a, 1 / values[i]))
        
     
        def bfs(src, target):
            if src not in adj or target not in adj:
                return -1
            q = deque([(src, 1)])
            visit = set([src])
            while q:
                node, weight = q.popleft()
                if node == target:
                    return weight
                
                for nei, w in adj[node]:
                    if nei not in visit:
                        q.append((nei, w * weight))
                        visit.add(nei)
            return -1
        return [bfs(q1, q2) for q1, q2 in queries]