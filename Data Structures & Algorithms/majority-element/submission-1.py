class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        candident = None

        for num in nums:
            if count == 0:
                candident = num

            if num == candident:
                count += 1
            else:
                count -= 1

        return candident