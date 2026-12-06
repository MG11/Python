from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = [(-count, character) for character, count in Counter(s).items()]
        heapq.heapify(heap)
        result = []
        previous_count, previous_character = 0, ""
        while heap:
            count, character = heapq.heappop(heap)
            result.append(character)
            if previous_count < 0:
                heapq.heappush(heap, (previous_count, previous_character))
            previous_count, previous_character = count + 1, character
        return "".join(result) if previous_count == 0 else ""
