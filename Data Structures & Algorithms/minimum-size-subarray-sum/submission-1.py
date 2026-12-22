
from bisect import bisect_left

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)

        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        min_length = float('inf')

        for i in range(n):
            required = prefix[i] + target

            j = bisect_left(prefix, required, i + 1)

            if j <= n:
                min_length = min(min_length, j - i)

        return 0 if min_length == float('inf') else min_length
