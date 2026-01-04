
from collections import deque

def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current = queue.popleft()
        for neighbor in range(len(capacity_matrix)):
            if not visited[neighbor] and capacity_matrix[current][neighbor] - flow_matrix[current][neighbor] > 0:
                parent[neighbor] = current
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)
    return False


def edmonds_karp(capacity_matrix, source, sink):
    n = len(capacity_matrix)
    flow_matrix = [[0] * n for _ in range(n)]
    parent = [-1] * n
    max_flow = 0

    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        path_flow = float("inf")
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity_matrix[u][v] - flow_matrix[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            flow_matrix[u][v] += path_flow
            flow_matrix[v][u] -= path_flow
            v = u

        max_flow += path_flow

    return max_flow


if __name__ == "__main__":
    capacity_matrix = [
        [0,0,25,20,15,20] + [0]*14,
        [0,0,0,10,15,30] + [0]*14,

        [0,0,0,0,0,0,15,10,20] + [0]*11,
        [0,0,0,0,0,0,0,0,0,15,10,25] + [0]*8,
        [0,0,0,0,0,0,0,0,0,0,0,0,20,15,10] + [0]*5,
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,20,10,15,5,10],
    ] + [[0]*20 for _ in range(14)]

    source = 0
    sink = 19

    print("Максимальний потік:", edmonds_karp(capacity_matrix, source, sink))
