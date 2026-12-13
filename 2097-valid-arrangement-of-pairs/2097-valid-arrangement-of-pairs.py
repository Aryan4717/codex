from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build directed edges and track outgoing minus incoming degree.
        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        # An Eulerian path starts at the node with one extra outgoing edge.
        start = pairs[0][0]
        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        # Consume each edge once. Add nodes when no outgoing edges remain.
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        # Backtracking builds the path in reverse order.
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
