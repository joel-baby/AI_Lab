class Node:
    def __init__(self,name):
        self.name = name
        self.connections = []

    def add_connections(self,node):
        self.connections.append(node)

def create_graph():

    no_nodes = int(input("Enter the no of nodes "))
    nodes = {}

    for i in range(no_nodes):
        
        name = input(f"Enter value for node {i+1} ")
        nodes[name] = Node(name)

    for node in nodes:
        count = int(input(f"Enter the no of connections to {node} : "))

        for i in range(count):
            x = input(f"Enter connection {i+1} ")
            nodes[node].add_connections(nodes[x])

    for node_name,connects in nodes.items():
        print(f"{node_name} : {", ".join([n.name for n in connects.connections])}")

    return nodes

def dfs(nodes):

    starting_node = input("Enter the starting node : ")
    destination_node = input("Enter the destination node : ")
    destination_node = nodes[destination_node]
    stack = [nodes[starting_node]]
    visited = set()

    while stack:

        current_node = stack.pop()

        if current_node.name in visited:
            continue
        else:
            print(f"{current_node.name} visited")
            visited.add(current_node.name)

            if current_node.name == destination_node.name:
                print("Destination reached..")
                return

            for neighbor in current_node.connections:
                if neighbor.name not in visited:
                    stack.append(neighbor)

nodes = create_graph()

dfs(nodes)