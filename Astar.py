import heapq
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

open_list = []
heapq.heappush(open_list, (0, start))
came_from = {}
cost_so_far = {start: 0}

while open_list:
    _, current = heapq.heappop(open_list)

    if current == goal:
        break

    x, y = current
    for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 5 and 0 <= ny < 5 and maze[nx][ny] == 0:
            new_cost = cost_so_far[current] + 1
            if (nx, ny) not in cost_so_far or new_cost < cost_so_far[(nx, ny)]:
                cost_so_far[(nx, ny)] = new_cost
                priority = new_cost + heuristic((nx, ny), goal)
                heapq.heappush(open_list, (priority, (nx, ny)))
                came_from[(nx, ny)] = current

path = []
cur = goal
while cur != start:
    path.append(cur)
    cur = came_from[cur]
path.append(start)
path.reverse()

print("A* Path:", path)

plt.imshow(maze, cmap="gray")
for x, y in path:
    plt.scatter(y, x, c='green')
plt.title("A* Path Visualization")
plt.show()
