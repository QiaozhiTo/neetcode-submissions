class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0:
            return False
        subset = [0] * k
        target = sum(nums) // k
        nums.sort(reverse = True)

        def dfs(i):
            if i == len(nums):
                return True
            for j in range(k):
                if subset[j] + nums[i] > target:
                    continue
                subset[j] += nums[i]
                if dfs(i + 1):
                    return True
                subset[j] -= nums[i]
                if subset[j] == 0:
                    break
            return False
        return dfs(0)
