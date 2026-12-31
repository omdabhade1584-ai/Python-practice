
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        if not strs:
            return ""

        prefix = ""

        for i in range(len(strs[0])):

            char = strs[0][i]

            for s in strs:

                if i >= len(s) or s[i] != char:
                    return prefix

            prefix += char

        return prefix
s = Solution()

print(s.longestCommonPrefix(["flower", "flow", "flight"]))
print(s.longestCommonPrefix(["dog", "racecar", "car"]))
print(s.longestCommonPrefix(["apple", "application", "app"]))
print(s.longestCommonPrefix(["abc", "abc", "abc"]))