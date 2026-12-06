class Solution:
    def minInsertions(self, s: str) -> int:
        needed, additions = 0, 0
        for character in s:
            if character == "(":
                if needed % 2:
                    additions += 1
                    needed -= 1
                needed += 2
            else:
                needed -= 1
                if needed < 0:
                    additions += 1
                    needed = 1
        return additions + needed
