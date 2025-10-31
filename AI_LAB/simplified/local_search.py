import random

colors = ['red', 'green', 'blue']

def count_conflicts(graph, coloring):
    """Count edges where both nodes have the same color"""
    conflicts = 0
    for node in graph:
        for neighbor in graph[node]:
            if coloring[node] == coloring[neighbor]:
                conflicts += 1
    return conflicts // 2

def hill_climb(graph):
    """Find a valid coloring using hill climbing"""
    # Start with random colors
    coloring = {node: random.choice(colors) for node in graph}
    print("Starting coloring:", coloring)
    print("Initial conflicts:", count_conflicts(graph, coloring))
    
    improved = True
    steps = 0
    
    while improved:
        improved = False
        current_conflicts = count_conflicts(graph, coloring)
        
        # Try changing each node's color
        for node in graph:
            for color in colors:
                if color != coloring[node]:
                    # Test new color
                    old_color = coloring[node]
                    coloring[node] = color
                    new_conflicts = count_conflicts(graph, coloring)
                    
                    if new_conflicts < current_conflicts:
                        print(f"Step {steps + 1}: Node {node} {old_color} → {color}")
                        current_conflicts = new_conflicts
                        improved = True
                        steps += 1
                        break
                    else:
                        # Undo change
                        coloring[node] = old_color
            
            if improved:
                break
    
    print(f"\nFinal coloring: {coloring}")
    print(f"Final conflicts: {count_conflicts(graph, coloring)}")
    return coloring

# Example graphs
if __name__ == "__main__":
    # Simple triangle graph
    graph = {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1]
    }
    
    print("=== Graph Coloring with Hill Climbing ===\n")
    hill_climb(graph)