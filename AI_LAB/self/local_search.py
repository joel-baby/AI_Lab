import random

colors = ["red","blue","green"]

def count_conflict(coloring,graph):
    count = 0

    for node in graph:
        for neighbor in graph[node]:
            if coloring[node] == coloring[neighbor]:
                count += 1

    return count


def hill_climb(graph):
    coloring = {node: random.choice(colors) for node in graph}

    print(coloring)
    
    current_conflict = count_conflict(coloring,graph)

    print(f"Current conflict : {current_conflict}")

    improved = True
    step = 0

    if current_conflict == 0:
        print("Hill Climbing done !")
        improved = False

    while improved:
        improved = False
        current_conflict = count_conflict(coloring,graph)

        for node in graph:
            for color in colors:

                if coloring[node] != color:

                    prev_color = coloring[node]
                    coloring[node] = color

                    new_conflict = count_conflict(coloring,graph)
                    if new_conflict < current_conflict:
                        current_conflict = new_conflict
                        improved = True
                        step += 1
                        print(f"New assigment in step {step} : {coloring}")
                    else:
                        coloring[node] = prev_color

                if improved:
                    break

    print(f"Final assignment : {coloring}")
    



def make_graph() -> dict:

    no_nodes = int(input("Enter the no of nodes : "))
    graph = {}

    for i in range(no_nodes):
        name = input(f"Enter the name of node {i+1} : ").strip()
        neighbors = input(f"Enter the neighbors of {name} : ").strip().split()
        graph[name] = neighbors

    return graph
    

if __name__ == "__main__":

    graph = make_graph()
    print(graph)
    hill_climb(graph)