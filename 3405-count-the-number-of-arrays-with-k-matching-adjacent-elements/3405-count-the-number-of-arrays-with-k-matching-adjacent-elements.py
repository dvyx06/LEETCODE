class Solution:
    def countGoodArrays(self, n: int, m: int, k: int) -> int:
        MOD = 10**9 + 7
        num = den = 1
        for i in range(1, k + 1):
            num = num * (n - i) % MOD
            den = den * i % MOD

        comb = num * pow(den, -1, MOD) % MOD

        return comb * m * pow(m - 1, n - 1 - k, MOD) % MOD