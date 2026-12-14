class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        for i in range(len(strs[0])):
            char = strs[0][i]

            for s in strs:
                if i >= len(s) or char != s[i]:
                    return prefix

            prefix += char

        return prefix