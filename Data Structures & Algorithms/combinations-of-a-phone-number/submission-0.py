class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        digitMap = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }
        res = []
        cur = []
        def dfs(i):
            if i >= len(digits):
                res.append("".join(cur))
                return 
            for c in digitMap[int(digits[i])]:
                cur.append(c)
                dfs(i + 1)
                cur.pop()
        dfs(0)
        return res if digits else []
