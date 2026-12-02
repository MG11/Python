import math

class Solution:
    def maxDistToClosest(self, seats: list[int]) -> int:
        n = len(seats)

        # Left-to-right pass
        arr1 = []
        last_person = -1
        for i in range(n):
            if seats[i] == 1:
                last_person = i
                arr1.append(0)
            else:
                arr1.append(math.inf if last_person == -1 else i - last_person)

        # Right-to-left pass
        arr2 = []
        last_person = -1
        for i in range(n - 1, -1, -1):
            if seats[i] == 1:
                last_person = i
                arr2.append(0)
            else:
                arr2.append(math.inf if last_person == -1 else last_person - i)
        arr2.reverse()

        ans = 0
        for i in range(n):
            ans = max(ans, min(arr1[i], arr2[i]))

        return ans
