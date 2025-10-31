from collections import deque

GOAL = [1, 2, 3,
        4, 5, 6,
        7, 8, 0]   # 0 = blank space


def print_board(state):
    """Prints the 3x3 board"""
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def get_neighbors(state):
    """Returns all possible next states from current state"""
    neighbors = []
    zero_index = state.index(0)
    x, y = divmod(zero_index, 3)  # Get row, column of blank

    moves = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

    for move, (dx, dy) in moves.items():
        new_x, new_y = x + dx, y + dy

        # Check if the new move is valid
        if 0 <= new_x < 3 and 0 <= new_y < 3:
            new_index = new_x * 3 + new_y
            new_state = state.copy()

            # Swap blank with new position
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]

            neighbors.append((new_state, move))
    return neighbors


def bfs(start):
    """Performs Breadth-First Search to reach goal"""
    queue = deque([(start, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()
        if tuple(state) in visited:
            continue
        visited.add(tuple(state))

        if state == GOAL:
            return path

        for neighbor, move in get_neighbors(state):
            if tuple(neighbor) not in visited:
                queue.append((neighbor, path + [move]))

    return None


def main():
    print("8 PUZZLE SOLVER (Using BFS)\n")
    start = list(map(int, input("Enter 9 numbers (0-8) separated by space, 0 = blank: ").split()))

    print(start)

    print("\nSolving...\n")
    path = bfs(start)

    if not path:
        print("❌ Goal not reachable!")
        return

    print("✅ Goal Reached!")
    print(f"Total Moves: {len(path)}")
    print("Path:", " -> ".join(path))

    # Show each move visually
    state = start
    for i, move in enumerate(path, start=1):
        print(f"\nMove {i}: {move}")
        for next_state, mv in get_neighbors(state):
            if mv == move:
                state = next_state
                break
        print_board(state)

main()