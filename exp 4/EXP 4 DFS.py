
graph = {
    0: [1],
    1: [3],
    2: [1],
    3: [4, 2],
    4: [5],
    5: [7],
    6: [4],
    7: [6]
}

def dfs(node, visited=None):
    if visited is None:
        visited = []

    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(neighbour, visited)

    return visited

print("DFS:", dfs(0))
