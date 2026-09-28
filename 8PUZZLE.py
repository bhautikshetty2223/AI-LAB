"""initial = (1, 2, 3, 
           4, 7, 5, 
           6, 8, 0)

goal = (1, 2, 3, 
        4, 0, 5, 
        6, 7, 8)


def count_inversions(state):
    flat = [tile for tile in state if tile != 0]
    inversions = 0
    for i in range(len(flat)):
        for j in range(i + 1, len(flat)):
            if flat[i] > flat[j]:
                inversions += 1
    return inversions


def is_solvable(initial, goal):
    return (count_inversions(initial) % 2) == (count_inversions(goal) % 2)


def get_neighbors(state):
    neighbors = []
    blank = state.index(0)
    row, col = divmod(blank, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right

    for dr, dc in moves:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col
            new_state = list(state)
            new_state[blank], new_state[new_blank] = (
                new_state[new_blank],
                new_state[blank],
            )
            neighbors.append(tuple(new_state))

    return neighbors


def reconstruct_path(parent_map, goal):
    path = []
    curr = goal
    while parent_map[curr] is not None:
        path.append(curr)
        curr = parent_map[curr]
    path.reverse()
    return path


# BFS using a standard Python list
def bfs(initial, goal):
    if not is_solvable(initial, goal):
        return None

    queue = [initial]
    parent = {initial: None}

    while queue:
        state = queue.pop(0)

        if state == goal:
            return reconstruct_path(parent, goal)

        for next_state in get_neighbors(state):
            if next_state not in parent:
                parent[next_state] = state
                queue.append(next_state)

    return None


# DFS with depth limit raised to 100
def dfs(initial, goal, max_depth=100):
    if not is_solvable(initial, goal):
        return None

    stack = [(initial, [initial])]

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path[1:]

        if len(path) <= max_depth:
            for next_state in get_neighbors(state):
                if next_state not in path:
                    stack.append((next_state, path + [next_state]))

    return None


def print_state(state):
    for i in range(0, 9, 3):
        print(state[i : i + 3])
    print()


# Execution
print("--- BFS Solution ---")
bfs_path = bfs(initial, goal)
if bfs_path:
    print(f"Number of moves: {len(bfs_path)}")
    print("Initial State:")
    print_state(initial)
    for i, state in enumerate(bfs_path, 1):
        print(f"Move {i}:")
        print_state(state)
else:
    print("No solution found or puzzle is unsolvable.")

print("--- DFS Solution ---")
dfs_path = dfs(initial, goal)
if dfs_path:
    print(f"Number of moves: {len(dfs_path)}")
else:
    print("No solution found within depth limit.")"""

initial = (1, 2, 3,
           4, 7, 5,
           6, 8, 0)

goal = (1, 2, 3,
        4, 0, 5,
        6, 7, 8)


def count_inversions(state):
    flat = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(flat)):
        for j in range(i + 1, len(flat)):
            if flat[i] > flat[j]:
                inversions += 1

    return inversions


def is_solvable(initial, goal):
    return count_inversions(initial) % 2 == count_inversions(goal) % 2


def get_neighbors(state):

    neighbors = []

    blank = state.index(0)

    row = blank // 3
    col = blank % 3

    moves = [
        (-1, 0),   
        (1, 0),    
        (0, -1),   
        (0, 1)    
    ]

    for dr, dc in moves:

        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_blank = new_row * 3 + new_col

            new_state = list(state)

            new_state[blank], new_state[new_blank] = new_state[new_blank], new_state[blank]

            neighbors.append(tuple(new_state))

    return neighbors


def reconstruct_path(parent_map, goal):

    path = []

    current = goal

    while parent_map[current] is not None:
        path.append(current)
        current = parent_map[current]

    path.reverse()

    return path



def bfs(initial, goal):

    if not is_solvable(initial, goal):
        return None

    queue = [initial]
    front = 0

    parent = {
        initial: None
    }

    while front < len(queue):

        state = queue[front]
        front += 1

        if state == goal:
            return reconstruct_path(parent, goal)

        for next_state in get_neighbors(state):

            if next_state not in parent:

                parent[next_state] = state

                queue.append(next_state)

    return None



def dfs(initial, goal, max_depth=100):

    if not is_solvable(initial, goal):
        return None

    stack = [(initial, [initial])]

    while stack:

        state, path = stack.pop()

        if state == goal:
            return path[1:]

        if len(path) - 1 < max_depth:

            for next_state in get_neighbors(state):

                # Avoid cycles in current path
                if next_state not in path:

                    stack.append(
                        (next_state, path + [next_state])
                    )

    return None


def print_state(state):

    for i in range(0, 9, 3):
        print(state[i:i + 3])

    print()




print("----- BFS Solution -----")

bfs_path = bfs(initial, goal)

if bfs_path is not None:

    print("Number of moves:", len(bfs_path))

    print("\nInitial State:")
    print_state(initial)

    for i, state in enumerate(bfs_path, 1):

        print("Move", i)
        print_state(state)

else:

    print("No solution found.")


print("----- DFS Solution -----")

dfs_path = dfs(initial, goal)

if dfs_path is not None:

    print("Number of moves:", len(dfs_path))

else:

    print("No solution found within depth limit.")
