import networkx as nx
import matplotlib.pyplot as plt

def is_valid(node, color, assignment, graph):
    """Check if assigning color to node is valid (CSP constraint)"""
    for neighbor in graph[node]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment, nodes, graph, colors):
    """Backtracking CSP solver"""
    if len(assignment) == len(nodes):
        return assignment

    # Select unassigned node
    node = [n for n in nodes if n not in assignment][0]

    for color in colors:
        if is_valid(node, color, assignment, graph):
            assignment[node] = color
            result = backtrack(assignment, nodes, graph, colors)
            if result:
                return result
            del assignment[node]  # Backtrack

    return None

# Input nodes
num_nodes = int(input("Enter number of nodes: "))
nodes = []

for i in range(num_nodes):
    node_name = input(f"Enter name for node {i+1}: ")
    nodes.append(node_name)

# Initialize graph with sets to avoid duplicates
graph = {node: set() for node in nodes}

# Input connections
print("\nNow enter connections for each node (space-separated, or press Enter for none):")
for node in nodes:
    neighbors_input = input(f"Enter nodes connected to {node}: ").strip()
    if neighbors_input:
        neighbors = neighbors_input.split()
        for neighbor in neighbors:
            if neighbor in nodes and neighbor != node:
                graph[node].add(neighbor)
            elif neighbor not in nodes and neighbor:
                print(f"Warning: '{neighbor}' is not a valid node. Skipping.")

# Make graph undirected
for u in graph:
    for v in list(graph[u]):  # Use list() to avoid changing set during iteration
        graph[v].add(u)

# Convert sets back to lists for consistency
graph = {node: list(neighbors) for node, neighbors in graph.items()}

# Input colors
colors = input("\nEnter available colors (space-separated): ").split()

# Display CSP formulation
print("\n" + "="*50)
print("CSP Formulation:")
print("="*50)
print(f"Variables (Nodes): {nodes}")
print(f"Domain (Colors): {colors}")
print("Constraints: Adjacent nodes must not share the same color")
print("\nEdge Constraints:")
for u in graph:
    for v in graph[u]:
        if nodes.index(u) < nodes.index(v):  # Avoid duplicate constraints
            print(f"  {u} ≠ {v}")

# Solve CSP
solution = backtrack({}, nodes, graph, colors)

# Display results
print("\n" + "="*50)
print("Graph Adjacency List:")
print("="*50)
for node, neighbors in graph.items():
    print(f"{node}: {neighbors if neighbors else '[]'}")

if solution:
    print("\n" + "="*50)
    print("Solution (Node: Assigned Color):")
    print("="*50)
    for node, color in solution.items():
        print(f"  {node}: {color}")

    # Visualize
    try:
        G = nx.Graph()
        for u in graph:
            for v in graph[u]:
                G.add_edge(u, v)

        node_colors = [solution[node] for node in G.nodes]

        plt.figure(figsize=(8, 8))
        pos = nx.spring_layout(G, seed=42)  # Fixed layout for consistency
        nx.draw(
            G,
            pos,
            with_labels=True,
            node_color=node_colors,
            node_size=1500,
            font_size=14,
            font_color="white",
            font_weight="bold",
            edge_color="gray",
            width=2
        )
        plt.title("Graph Coloring Solution", fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print(f"\nVisualization error: {e}")
        print("Make sure color names are valid matplotlib colors (e.g., red, blue, green, yellow)")
else:
    print("\n" + "="*50)
    print("No solution found with the given colors.")
    print("="*50)
    print("Try adding more colors or check if the graph is colorable with the given number of colors.")