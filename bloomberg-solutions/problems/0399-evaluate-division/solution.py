from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations, values, queries):
        graph = defaultdict(list)
        for (a, b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1.0 / value))
        answers = []
        for source, target in queries:
            if source not in graph or target not in graph:
                answers.append(-1.0)
                continue
            queue = deque([(source, 1.0)])
            visited = {source}
            answer = -1.0
            while queue:
                node, ratio = queue.popleft()
                if node == target:
                    answer = ratio
                    break
                for neighbor, weight in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, ratio * weight))
            answers.append(answer)
        return answers
