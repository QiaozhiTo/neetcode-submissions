class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort(reverse = True)
        if sum(nums) % k != 0:
            return False
        Target = sum(nums) // k
        side = [0] * k 

        def dfs(i):
            if i == len(nums):
                return True
            for j in range(k):
                if side[j] + nums[i] > Target:
                    continue
                side[j] += nums[i]
                if dfs(i + 1):
                    return True
                side[j] -= nums[i]
                if side[j] == 0:
                    break
            return False
        return dfs(0)
    