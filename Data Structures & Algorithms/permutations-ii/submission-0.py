class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        count = Counter(nums)

        def dfs():
            if len(perm) == len(nums):
                res.append(perm[:])
                return 
            for key in count.keys():
                if count[key] > 0:
                    perm.append(key)
                    count[key] -= 1
                    dfs()
                    perm.pop()
                    count[key] += 1
        dfs()
        return res