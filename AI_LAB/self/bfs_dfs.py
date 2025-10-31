from collections import deque

class Node:
    
    def __init__(self,name):
        self.name = name
        self.connections = []

    def add_connections(self,node):
        self.connections.append(node)

def create_graph():

    no_nodes = int(input("Enter the no of nodes : "))
    nodes = {}
    for i in range(no_nodes):
        name = input(f"Enter value Node {i+1} : ").strip()
        nodes[name] = Node(name)

    for node in nodes:
        no_connections = int(input(f"Enter the no of connections {node} : "))
        for i in range(no_connections):
            connection = input(f"Enter connection {i+1} : ")
            nodes[node].add_connections(nodes[connection])

    for node , connects in nodes.items():
        connect = [n.name for n in connects.connections]
        print(f"{node} : {' -> '.join(connect) if connect else 'no connection'}")

    return nodes

def dfs(starting_node,destination_node):
    stack = [starting_node]
    visited = set()

    while stack:
        current_node = stack.pop()
        visited.add(current_node.name)

        print(f"Visited {current_node.name}")

        if current_node.name == destination_node.name:
            print("Destination reached !")
            return

        for neighbours in reversed(current_node.connections):
            if neighbours.name not in visited:
                stack.append(neighbours)

def bfs(starting_node,destination_node):
    queue = deque([starting_node])
    visited = set([starting_node.name])

    while queue:
        current_node = queue.popleft()

        print(f"Visited {current_node.name}")

        if current_node.name == destination_node.name:
            print("Destination reached !")
            return

        for neigbours in current_node.connections:
            if neigbours.name not in visited:
                visited.add(neigbours.name)
                queue.append(neigbours)
        
nodes = create_graph()

starting_node = input("Enter the starting node : ").strip()
destination_node = input("Enter the destination node : ").strip()

while(True):
    
    choice = int(input("Enter choice 1 for bfs , 2 for dfs and 3 for exit : "))

    if choice == 1:
        bfs(nodes[starting_node],nodes[destination_node])

    elif choice == 2:
        dfs(nodes[starting_node],nodes[destination_node])

    elif choice == 3:
        exit

    else : print("wrong choice")