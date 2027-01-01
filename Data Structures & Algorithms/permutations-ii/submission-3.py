# class Solution:
#     def permuteUnique(self, nums: List[int]) -> List[List[int]]:
#         # contains duplicates
#         # return unique permutations

#         nums.sort()
#         res = []
#         perm = []
#         def dfs(nums, pick):
#             if len(perm) == len(nums):
#                 res.append(perm.copy())
#                 return 
#             for i in range(len(nums)):
#                 if pick[i] or (i > 0 and nums[i] == nums[i - 1] and not pick[i - 1]):
#                     continue
#                 perm.append(nums[i])
#                 pick[i] = True
#                 dfs(nums, pick)
#                 perm.pop()
#                 pick[i] = False
                    
#         dfs(nums, [False] * len(nums))
#         return res

class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        Count = Counter(nums)
        res = []
        perm = []
        def dfs():
            if len(perm) == len(nums):
                res.append(perm[:])
                return 
            for num in Count:
                if Count[num] > 0:
                    perm.append(num)
                    Count[num] -= 1
                    dfs()
                    perm.pop()
                    Count[num] += 1
        dfs()
        return res