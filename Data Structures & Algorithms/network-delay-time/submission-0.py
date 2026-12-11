class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        heap = [(0, k)]
        heapq.heapify(heap)
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))
        
        visit = set()
        while heap:
            t, node = heapq.heappop(heap)
            if node in visit:
                continue
            visit.add(node)
            time = t

            for nextNode, t2 in adj[node]:
                if nextNode not in visit:
                    heapq.heappush(heap, (t + t2, nextNode))
        return time if len(visit) == n else -1
                