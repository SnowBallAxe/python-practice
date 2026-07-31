class Solution:
    def gcdSum(self, nums: list[int]) -> int:

        ans = 0
        n = len(nums)
        prefixGcd = []
        mx = 0

        for i in range(n):
            mx = max(mx, nums[i])
            prefixGcd.append(self.gcd(nums[i], mx))

        prefixGcd.sort()

        for i in range(n // 2):
            ans += self.gcd(prefixGcd[i], prefixGcd[n - 1 - i])
        return ans

    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a
