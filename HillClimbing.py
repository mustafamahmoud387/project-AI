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

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

current = start
path = [current]

while current != goal:
    x, y = current
    neighbors = []

    for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5 and maze[nx][ny] == 0:
            neighbors.append((nx, ny))

    if not neighbors:
        break

    next_move = min(neighbors, key=lambda n: heuristic(n, goal))

    if heuristic(next_move, goal) >= heuristic(current, goal):
        break

    current = next_move
    path.append(current)

print("Hill Climbing Path:", path)

plt.imshow(maze, cmap="gray")
for x, y in path:
    plt.scatter(y, x, c='orange')
plt.title("Hill Climbing Path Visualization")
plt.show()
