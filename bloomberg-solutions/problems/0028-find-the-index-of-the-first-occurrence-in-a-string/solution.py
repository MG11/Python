class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        prefix = [0] * len(needle)
        matched = 0
        for i in range(1, len(needle)):
            while matched and needle[i] != needle[matched]:
                matched = prefix[matched - 1]
            if needle[i] == needle[matched]:
                matched += 1
            prefix[i] = matched
        matched = 0
        for i, character in enumerate(haystack):
            while matched and character != needle[matched]:
                matched = prefix[matched - 1]
            if character == needle[matched]:
                matched += 1
            if matched == len(needle):
                return i - len(needle) + 1
        return -1
