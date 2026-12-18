class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))
        heap = [(0, k)]
        heapq.heapify(heap)
        visit = set()
        while heap:
            t, node = heapq.heappop(heap)
            if node in visit:
                continue
            time = t
            visit.add(node)
            
            
            for v, t2 in adj[node]:
                if v not in visit:
                    heapq.heappush(heap, (t + t2, v))
        
        return time if len(visit) == n else -1
