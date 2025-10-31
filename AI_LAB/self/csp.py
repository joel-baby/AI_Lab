colors = ["red","blue","green"]

def get_neighbors(graph,node,assignment,color):
    for nei in graph[node]:
        if nei in assignment and assignment[nei] == color:
            return False
    return True

def backtracking(graph,assignment):
    if len(assignment) == len(graph):
        return assignment
    
    node = [n for n in graph if n not in assignment ][0]

    for color in colors:

        if get_neighbors(graph,node,assignment,color):
            assignment[node] = color

            result = backtracking(graph,assignment)

            if result:
                return result
        
            del assignment[node]

    return assignment

def main():
    
    no_nodes = int(input("Enter the no of nodes : "))

    graph = {}

    for i in range(no_nodes):
        name = input(f"Enter value for node {i+1} : ")
        graph[name] = []

        neigbor = input(f"Enter the neighbors of {name}: ").split()
        if neigbor :
            graph[name] = neigbor

    result = backtracking(graph,{})

    print(result)

main()