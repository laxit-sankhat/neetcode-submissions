class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        target = sorted(s1)

        for i in range(len(s2) - k + 1):
            window = sorted(s2[i:i+k])

            if window == target:
                return True

        return False