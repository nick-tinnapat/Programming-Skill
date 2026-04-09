from typing import List


class Solution:
    
    def minRefuelStops(self, target, startFuel, s):
        dp = [startFuel] + [0] * len(s)
        for i in range(len(s)):
            print('zzzzzzz')
            for t in range(i + 1)[::-1]:
                print(f'{dp[t]} >= {s[i][0]}')
                print(dp)
                if dp[t] >= s[i][0]:
                    dp[t + 1] = max(dp[t + 1], dp[t] + s[i][1])
                print(dp)

        for t, d in enumerate(dp):
            if d >= target: 
                print(t)
                return t
        return -1
        
Solution().minRefuelStops(100, 10, [[9, 20],[10, 70],[20, 20]])
# Solution().minRefuelStops(100, 10, [[9, 10],[10, 10],[20, 30],[30, 90]])