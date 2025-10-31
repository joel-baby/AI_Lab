from queue import PriorityQueue

def greedy_search(graph, heuristics, start, goal):
    """Greedy Best-First Search - uses only heuristic"""
    print("\n=== GREEDY BEST-FIRST SEARCH ===")
    
    pq = PriorityQueue()
    pq.put((heuristics[start], 0, start, [start]))
    visited = set()
    
    while not pq.empty():
        h, cost, node, path = pq.get()
        
        if node in visited:
            continue
        
        visited.add(node)
        print(f"Visit: {node} | Cost: {cost} | h: {h}")
        
        if node == goal:
            print(f"\n✓ Goal found!")
            print(f"Path: {' → '.join(path)}")
            print(f"Total cost: {cost}")
            return
        
        for neighbor, edge_cost in graph[node]:
            if neighbor not in visited:
                new_cost = cost + edge_cost
                pq.put((heuristics[neighbor], new_cost, neighbor, path + [neighbor]))
    
    print("Goal not reachable")

def a_star_search(graph, heuristics, start, goal):
    """A* Search - uses g(cost) + h(heuristic)"""
    print("\n=== A* SEARCH ===")
    
    pq = PriorityQueue()
    pq.put((heuristics[start], 0, start, [start]))
    visited = set()
    
    while not pq.empty():
        f, g, node, path = pq.get()
        
        if node in visited:
            continue
        
        visited.add(node)
        h = heuristics[node]
        print(f"Visit: {node} | g: {g} | h: {h} | f: {f}")
        
        if node == goal:
            print(f"\n✓ Goal found!")
            print(f"Path: {' → '.join(path)}")
            print(f"Total cost: {g}")
            return
        
        for neighbor, edge_cost in graph[node]:
            if neighbor not in visited:
                g_new = g + edge_cost
                f_new = g_new + heuristics[neighbor]
                pq.put((f_new, g_new, neighbor, path + [neighbor]))
    
    print("Goal not reachable")

# Example graph
if __name__ == "__main__":
    # Graph: dict with adjacency list (neighbor, cost)
    graph = {
        'S': [('A', 1), ('B', 4)],
        'A': [('B', 2), ('C', 5)],
        'B': [('C', 2)],
        'C': [('G', 3)],
        'G': []
    }
    
    # Heuristic values (estimated distance to goal)
    heuristics = {
        'S': 7,
        'A': 6,
        'B': 4,
        'C': 2,
        'G': 0
    }
    
    start = 'S'
    goal = 'G'
    
    print("Graph:")
    for node, connections in graph.items():
        print(f"  {node} (h={heuristics[node]}) → {connections}")
    
    # Run both algorithms
    greedy_search(graph, heuristics, start, goal)
    a_star_search(graph, heuristics, start, goal)