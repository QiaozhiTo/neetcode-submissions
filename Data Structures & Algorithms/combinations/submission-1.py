# class Solution:
#     def combine(self, n: int, k: int) -> List[List[int]]:
#         res = []
#         cur = []
#         def dfs(i):
#             if len(cur) == k:
#                 res.append(cur.copy())
#                 return 
#             if i > n:
#                 return 
#             cur.append(i)
#             dfs(i + 1)
#             cur.pop()
#             dfs(i + 1)
#         dfs(1)
#         return res

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        cur = []
        def dfs(start):
            if len(cur) == k:
                res.append(cur.copy())
                return 
            for i in range(start, n + 1):
                cur.append(i)
                dfs(i + 1)
                cur.pop()
        dfs(1)
        return res