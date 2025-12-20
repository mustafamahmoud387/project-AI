import matplotlib.pyplot as plt

maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (4, 4)

visited = set()
path = []

def dfs(position):
    if position == goal:
        path.append(position)
        return True

    if position in visited:
        return False

    visited.add(position)
    x, y = position

    if maze[x][y] == 1:
        return False

    directions = [(0,1),(1,0),(0,-1),(-1,0)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5:
            if dfs((nx, ny)):
                path.append(position)
                return True

    return False

dfs(start)
path.reverse()
print("DFS Path:", path)

plt.imshow(maze, cmap="gray")
for x, y in path:
    plt.scatter(y, x, c='red')
plt.title("DFS Path Visualization")
plt.show()
