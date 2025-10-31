class Node:
    def __init__(self,name):
        self.name = name
        self.connections = []

    def add_connections(self,name):
        self.connections.append(name)

def letdo():

    nodes = {}

    for i in range(3):
        node_name = input(f"Enter name for node {i+1} ")

        nodes[node_name] = Node(node_name)
        
    for node in nodes:
        no_connections = int(input("Enter no of connections : "))

        for i in range(no_connections):
            connect = input(f"Enter connection {i+1} ")
            nodes[node].add_connections(nodes[connect])

    for node,connection in nodes.items():
        print(f"{node} : {". ".join([n.name for n in connection.connections])}")

letdo()