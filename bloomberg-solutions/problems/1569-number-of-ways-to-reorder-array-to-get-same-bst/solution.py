class Solution:
    def numOfWays(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        n = len(nums)
        left, right = [-1] * n, [-1] * n
        for node in range(1, n):
            parent = 0
            while True:
                children = left if nums[node] < nums[parent] else right
                if children[parent] == -1:
                    children[parent] = node
                    break
                parent = children[parent]
        factorial = [1] * (n + 1)
        for i in range(1, n + 1):
            factorial[i] = factorial[i - 1] * i % mod
        inverse = [1] * (n + 1)
        inverse[n] = pow(factorial[n], mod - 2, mod)
        for i in range(n, 0, -1):
            inverse[i - 1] = inverse[i] * i % mod
        size, ways = [0] * n, [0] * n
        for node in range(n - 1, -1, -1):
            a, b = left[node], right[node]
            sa, sb = (size[a] if a != -1 else 0), (size[b] if b != -1 else 0)
            wa, wb = (ways[a] if a != -1 else 1), (ways[b] if b != -1 else 1)
            size[node] = sa + sb + 1
            choices = factorial[sa + sb] * inverse[sa] * inverse[sb] % mod
            ways[node] = choices * wa * wb % mod
        return (ways[0] - 1) % mod
