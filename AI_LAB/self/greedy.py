from queue import PriorityQueue

def greedy(graph,hurestic,start,destination):
    pq = PriorityQueue()
    visited = set()

    pq.put((hurestic[start],0,start,[start]))

    while not pq.empty():

        h,cost,node,path = pq.get()

        if node in visited:
            continue

        print("Visited ",node)
        visited.add(node)

        if node == destination:
            print("Destination reached !")
            print(f"Path : {' -> '.join(path)}")
            print("Cost : ",cost)
            return

        for neighbor,new_cost in graph[node]:
            if neighbor not in visited:
                pq.put((hurestic[neighbor],cost+new_cost,neighbor,path+[neighbor]))
    

def get_graph():
    
    no_nodes = int(input("Enter the no of nodes : "))
    graph = {}
    hurestic = {}
    for i in range(no_nodes):
        name = input(f"Enter name node {i+1} : ")
        no_neighbors = int(input(f"Enter the no of neighbors {name} : "))
        graph[name] = []
        for j in range(no_neighbors):
            neighbor = input("Enter name of neighbor : ")
            cost = int(input("Enter cost of neighbor : "))
            graph[name].append((neighbor,cost))

    for node in graph:
        hures = int(input(f"Enter the hurestic value {node} : "))
        hurestic[node] = hures

    return graph,hurestic

def main():

    graph, hurestic = get_graph()

    start = input("Enter starting node : ")
    des = input("Enter destination node : ")

    print("Enter\n1.For Greedy\n2.For A star")
    choice = int(input("Enter choice : "))

    if choice == 1:
        greedy(graph,hurestic,start,des)

    else : print("Invalid choice !")


main()