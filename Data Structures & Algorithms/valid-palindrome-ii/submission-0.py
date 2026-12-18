class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def isPlindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False

                left += 1
                right -= 1

            return True

        left = 0
        right = len(s) - 1

        while left < right:

            if s[left] != s[right]:
                return(
                    isPlindrome(left, right-1) or
                    isPlindrome(left+1, right)
                )

            left += 1
            right -= 1

        return True