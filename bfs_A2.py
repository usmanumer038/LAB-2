# task 1
# graph = {
#     '5': ['3', '7'],
#     '3': ['2', '4'],
#     '7': ['8'],
#     '2': [],
#     '4': ['8'],
#     '8': []
# }

# visited = []
# queue = []

# def bfs(visited, graph, node):
#     visited.append(node)
#     queue.append(node)

#     while queue:
#         m = queue.pop(0)
#         print(m, end=" ")

#         for neighbour in graph[m]:
#             if neighbour not in visited:
#                 visited.append(neighbour)
#                 queue.append(neighbour)

# print("Following is the Breadth-First Search:")
# bfs(visited, graph, '5')


# task 2


# task 3
# graph = {
#     'A': ['B', 'C', 'E'],
#     'B': ['A', 'D', 'E'],
#     'C': ['A', 'F', 'G'],
#     'D': ['B'],
#     'E': ['A', 'B'],
#     'F': ['C'],
#     'G': ['C']
# }

# visited = []
# queue = []

def bfs(visited, graph, node):
    visited.append(node)
    queue.append(node)

    while queue:
        m = queue.pop(0)
        print(m, end=" ")

#         for neighbour in graph[m]:
#             if neighbour not in visited:
#                 visited.append(neighbour)
#                 queue.append(neighbour)

# print("Following is the Breadth-First Search:")
# bfs(visited, graph, 'A')