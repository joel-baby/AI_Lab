def modus_ponens(premise, implication, conclusion):
    """
    If P then Q
    P is true
    Therefore Q is true
    """
    print(f"Rule: If {premise} then {conclusion}")
    print(f"Given: {premise} is true")
    print(f"Conclusion: {conclusion} is true ✓")

def modus_tollens(premise, implication, conclusion):
    """
    If P then Q
    Q is false
    Therefore P is false
    """
    print(f"Rule: If {premise} then {conclusion}")
    print(f"Given: {conclusion} is false")
    print(f"Conclusion: {premise} is false ✓")

def resolution(clauses):
    """
    Resolution with CNF clauses
    Example: [(1, -2), (-1, 3)] means (A OR NOT B) AND (NOT A OR C)
    """
    print("Input clauses:")
    for i, clause in enumerate(clauses, 1):
        print(f"  Clause {i}: {clause}")
    
    # Simple resolution: try to resolve first two clauses
    if len(clauses) >= 2:
        clause1 = set(clauses[0])
        clause2 = set(clauses[1])
        
        # Find complementary literals
        for lit in clause1:
            if -lit in clause2:
                # Resolve
                resolved = (clause1 - {lit}) | (clause2 - {-lit})
                if not resolved:
                    print("\nResult: Empty clause (Contradiction!) ⊥")
                else:
                    print(f"\nResolved: {tuple(sorted(resolved))}")
                return
    
    print("\nNo resolution possible")

# Example usage
if __name__ == "__main__":
    print("=== Logic Rules Solver ===\n")
    
    # Example 1: Modus Ponens
    print("1. MODUS PONENS")
    modus_ponens("it rains", "→", "ground is wet")
    
    print("\n" + "="*40 + "\n")
    
    # Example 2: Modus Tollens
    print("2. MODUS TOLLENS")
    modus_tollens("it rains", "→", "ground is wet")
    
    print("\n" + "="*40 + "\n")
    
    # Example 3: Resolution
    print("3. RESOLUTION")
    clauses = [(1, -2), (-1, 3)]  # (A OR NOT B) AND (NOT A OR C)
    resolution(clauses)
    
    print("\n" + "="*40 + "\n")
    
    # Example 4: Resolution with contradiction
    print("4. RESOLUTION (Contradiction)")
    clauses = [(1,), (-1,)]  # A AND NOT A
    resolution(clauses)