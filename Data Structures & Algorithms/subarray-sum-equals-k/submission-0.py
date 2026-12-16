class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefix = 0
        count = 0

        prefix_map = {0: 1}

        for num in nums:
            prefix += num

            required = prefix - k

            if required in prefix_map:
                count += prefix_map[required]

            prefix_map[prefix] = prefix_map.get(prefix, 0) + 1

        return count