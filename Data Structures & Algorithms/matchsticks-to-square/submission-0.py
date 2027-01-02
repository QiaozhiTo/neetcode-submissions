class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        matchsticks.sort(reverse = True)
        if sum(matchsticks) % 4 != 0:
            return False
        target = sum(matchsticks) // 4
        side = [0] * 4

        def dfs(i):
            if i == len(matchsticks):
                return True
            for j in range(4):
                if side[j] + matchsticks[i] > target:
                    continue
                side[j] += matchsticks[i]
                if dfs(i + 1):
                    return True
                side[j] -= matchsticks[i]
            return False

            
        return dfs(0)
