graph = {}
value = {}

def minmax(node,max_play):
    if node in value:
        return value[node],[node]
    
    if max_play:
        max_value = float('-inf')
        best_path = []

        for child in graph[node]:
            eval,path = minmax(child,False)

            if eval > max_value:
                max_value = eval
                best_path = [node] + path

        return max_value,best_path
    
    else:
        min_value = float('inf')
        best_path = []

        for child in graph[node]:
            eval,path = minmax(child,False)

            if eval < min_value:
                min_value = eval
                best_path = [node] + path

        return min_value,best_path

def main():
    no_nodes = int(input("Enter the no of nodes : "))

    for i in range(no_nodes):
        name = input(f"Enter the name for node {i+1} : ")
        graph[name] = []

        children = input(f"Enter children of node {name} : ")

        if children != "":
            graph[name] = [n.strip() for n in children.split()]

    for node in graph:
        if len(graph[node]) !=0:
            val = int(input(f"Enter the value of leaf node {node} : "))
            value[node] = val

    start = input("Enter the starting node : ")

    val, path = minmax(start,True)

    print("Value = ",val)
    print(f"Path : {' -> '.join(path)}")

main()
    