def minimax(node,max_player):
    if node in value:
        return value[node],[node]
    
    if max_player:
        best_value = float('-inf')
        best_path = []
        for child in graph[node]:
            val,path = minimax(child,False)
            if val > best_value:
                best_value = val
                best_path += path

        return best_value,best_path
    else:
        best_value = float('inf')
        best_path = []
        for child in graph[node]:
            val,path = minimax(node,True)
            if val < best_value:
                best_value = val
                best_path += path

        return best_value,best_path


graph = {}
value = {}

no_nodes = int(input("Enter the no of nodes : "))

for i in range(no_nodes):
    nod = input(f"Enter the value of node {i+1} : ")
    child = input(f"Enter the children of node {nod} (comma seperated) :")
    if child == '':
        graph[nod] = []
    else :
        graph[nod] = [x.strip() for x in child.split()]

for node in graph:
    if len(graph[nod]) == 0:
        val = int(input(f"Enter value for leap node {node} : "))
        value[node] = val

print(graph)
print(value)

root = input("Enter root node : ")

best_val,best_pa = minimax(root,True)

print