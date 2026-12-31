
import heapq

graph = {
    'S': [('A', 1), ('G', 12)],
    'A': [('B', 3), ('C', 1)],
    'B': [('D', 3)],
    'C': [('D', 1), ('G', 2)],
    'D': [('G', 3)],
    'G': []
}

def ucs(start, goal):
    queue = [(0, start, [start])]
    visited = []

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.append(node)

        if node == goal:
            print("Path:", " -> ".join(path))
            print("Total Cost:", cost)
            return

        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (cost + weight, neighbour, path + [neighbour])
                )

ucs('S', 'G')
