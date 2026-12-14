class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0

        dp = [0] * len(s)
        dp[0] = 1
        
        for i in range(1, len(s)):
            if s[i] != "0":
                dp[i] += dp[i - 1]
            if 10 <= int(s[i - 1] + s[i]) <= 26:
                dp[i] += dp[i - 2] if i >= 2 else 1
        return dp[-1]

        #2/2/6/2/2 6
        #2/2/6/2/2/6
        #2/2/6/2 2/6
        #2/2 6/2/2/6
        #2/2 6/2/2 6
        #2/2/6/2 2/6
        #2 2/6/2/2 6
        #2 2/6/2/2/6
        #2 2/6/2 2/6

        #1 2 3 3 6 9