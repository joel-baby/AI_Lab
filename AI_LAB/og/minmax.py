import math

class Node:
    def __init__(self, name, value=None):
        self.name = name
        self.value = value
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    def is_leaf(self):
        return len(self.children) == 0


def build_tree():
    """Build game tree with user input"""
    print("Build your game tree:")
    root_name = input("Enter root node name: ")
    root = Node(root_name)
    
    def add_children(node):
        num_children = input(f"How many children for '{node.name}'? (0 for leaf): ")
        
        if num_children == '0' or num_children == '':
            value = int(input(f"Enter value for leaf '{node.name}': "))
            node.value = value
            return
        
        for i in range(int(num_children)):
            child_name = input(f"  Child {i+1} name: ")
            child = Node(child_name)
            node.add_child(child)
            add_children(child)
    
    add_children(root)
    return root


def minimax(node, is_max):
    """Minimax algorithm - tries all paths"""
    if node.is_leaf():
        print(f"  Leaf '{node.name}' = {node.value}")
        return node.value
    
    if is_max:
        print(f"MAX at '{node.name}'")
        best = -math.inf
        for child in node.children:
            value = minimax(child, False)
            best = max(best, value)
        print(f"  '{node.name}' chose MAX = {best}")
        return best
    else:
        print(f"MIN at '{node.name}'")
        best = math.inf
        for child in node.children:
            value = minimax(child, True)
            best = min(best, value)
        print(f"  '{node.name}' chose MIN = {best}")
        return best


def alpha_beta(node, is_max, alpha, beta):
    """Alpha-Beta Pruning - skips unnecessary paths"""
    if node.is_leaf():
        print(f"  Leaf '{node.name}' = {node.value}")
        return node.value
    
    if is_max:
        print(f"MAX at '{node.name}' (α={alpha}, β={beta})")
        best = -math.inf
        for child in node.children:
            value = alpha_beta(child, False, alpha, beta)
            best = max(best, value)
            alpha = max(alpha, best)
            print(f"  Updated α={alpha}")
            
            if beta <= alpha:
                print(f"  ✂️ PRUNING! (β={beta} ≤ α={alpha})")
                break
        return best
    else:
        print(f"MIN at '{node.name}' (α={alpha}, β={beta})")
        best = math.inf
        for child in node.children:
            value = alpha_beta(child, True, alpha, beta)
            best = min(best, value)
            beta = min(beta, best)
            print(f"  Updated β={beta}")
            
            if beta <= alpha:
                print(f"  ✂️ PRUNING! (β={beta} ≤ α={alpha})")
                break
        return best


def main():
    root = build_tree()
    
    while True:
        print("\n" + "="*40)
        print("1. Run Minimax")
        print("2. Run Alpha-Beta Pruning")
        print("3. Exit")
        print("="*40)
        
        choice = input("Choice: ")
        
        if choice == '1':
            print("\n--- MINIMAX ---")
            result = minimax(root, True)
            print(f"\n✓ Optimal value: {result}")
        
        elif choice == '2':
            print("\n--- ALPHA-BETA PRUNING ---")
            result = alpha_beta(root, True, -math.inf, math.inf)
            print(f"\n✓ Optimal value: {result}")
        
        elif choice == '3':
            break

if __name__ == "__main__":
    main()