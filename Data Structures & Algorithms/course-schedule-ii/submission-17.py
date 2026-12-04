# class Solution:
#     def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
#         preMap = defaultdict(list)
#         for a, b in prerequisites:
#             preMap[a].append(b)
            
#         visit, cycle = set(), set()
#         res = []

#         def dfs(crs):
#             if crs in cycle:
#                 return False
#             if crs in visit:
#                 return True
#             cycle.add(crs)
#             for pre in preMap[crs]:
#                 if dfs(pre)== False:
#                     return False
#             cycle.remove(crs)
#             visit.add(crs)
#             res.append(crs)
#             return True
        
#         for crs in range(numCourses):
#             if  dfs(crs) == False:
#                 return []
#         return res
    
# if preMap[crs] == []:
#                 return True

# 为什么不能用清空的方式代表没有环的课？
# preMap[crs] == [] 有两种可能的含义,这段代码把它们混在一起了: 
#   1. 已经处理过(被你清空了),已经在 res 里
#   2. 本来就没有前置课,从来没被处理过,还不在 res 里
# 第二种情况直接 return True,这门课就永远不会被加进 res。

# Topological Sort (Kahn's Algorithm)
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        indegree = [0] * numCourses
        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1
        
        q = deque()
        for crs in range(numCourses):
            if indegree[crs] == 0:
                q.append(crs)
        
        output = []
        completed = 0
        while q:
            crs = q.popleft()
            output.append(crs)
            completed += 1
            for nextCrs in adj[crs]:
                indegree[nextCrs] -= 1
                if indegree[nextCrs] == 0:
                    q.append(nextCrs)
                
        if completed != numCourses:
            return []
        return output


