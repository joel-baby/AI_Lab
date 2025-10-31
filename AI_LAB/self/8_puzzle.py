from collections import deque

GOAL = [
    1,2,3,
    4,5,6,
    7,8,0
]


def print_board(state):
    for i in range(0,9,3):
        print(state[i:i+3])

def get_neighbor(state):

    neighbor = []
    zero_index = state.index(0)
    x,y = divmod(zero_index,3)

    moves = {'U': (-1,0), 'D': (1,0), 'L': (0,-1), 'R': (0,1)}

    for m , (dx,dy) in moves.items():
        new_x, new_y = x + dx , y + dy

        if 0 <= new_x < 3 and 0 <= new_y < 3:
            new_index = new_x * 3 + new_y
            new_state = state.copy()
            new_state[zero_index] , new_state[new_index] = new_state[new_index], new_state[zero_index]
            neighbor.append((new_state,m))

    return neighbor


def bfs(start):

    queue = deque([((start),[])])
    visited = set()

    while queue:

        state,path = queue.popleft()

        if tuple(state) in visited:
            continue

        visited.add(tuple(state))

        if state == GOAL:
            return path
        
        for neighbor, move in get_neighbor(state):
            if tuple(neighbor) not in visited:
                queue.append((neighbor,path + [move]))

    return []


def main():

    initial = list(map(int, input("Enter the initial state : ").split()))

    print(initial)

    path = bfs(initial)

    if path == []:
        print("Goal not reachable")

    else :

        print(f"Totat steps taken : ",len(path))
        print(f"Path taken : {' -> '.join(path)}")
        
        for moves in path:
            for neighbor , mov in get_neighbor(initial):
                if mov == moves:
                    initial = neighbor
            print_board(initial)
main()