class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_count, additions = 0, 0
        for character in s:
            if character == "(":
                open_count += 1
            elif open_count:
                open_count -= 1
            else:
                additions += 1
        return additions + open_count
