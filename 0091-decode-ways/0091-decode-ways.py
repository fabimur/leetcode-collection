class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1                          # cadena vacía: 1 forma
        dp[1] = 0 if s[0] == '0' else 1    # primer carácter solo

        for i in range(2, n + 1):
            # opción 1: el último dígito va solo
            if s[i-1] != '0':
                dp[i] = dp[i-1]
            # opción 2: los dos últimos dígitos van juntos
            num = int(s[i-2]) * 10 + int(s[i-1])
            if 10 <= num <= 26:
                dp[i] += dp[i-2]

        return dp[n]
        