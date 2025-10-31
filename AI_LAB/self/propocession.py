def modus_pollen():
    print("="*50)
    print("Modus Pollen\n")
    implication = input("Enter the implication : ").strip()
    premise = input("Enter the premise : ").strip()

    parts = implication.split(',')
    first = parts[0]
    second = parts[1]

    if first.replace("if","").strip() == premise:
        print("Implication :",implication)
        print("Premise :",premise.strip())
        print("Therefore",second.strip())

def modus_tollens():
    impplication = input("Enter the implication : ").strip()
    negated_consequent = input("Enter the negated consequent : ").strip()

    parts = impplication.split(',')
    first = parts[0]
    second = parts[1]

    if "not" not in negated_consequent and second != negated_consequent.replace("not","").strip():
        print("Entered negated consequent is not valid !")
    else :
        print("Implication :",impplication)
        print("Negated consequent : ",negated_consequent,)
        print(f"Therefor {first.replace("if","").strip()} is false")

def resolution(clauses):

    for i, clause in enumerate(clauses,1):
        print(f"Clause {i} is : {clause}")
    
    clause1 = set(clauses[0])
    clause2 = set(clauses[1])

    for lit in clause1:
        if -lit in clause2:
            result = (clause1 - {lit}) | (clause2 - {-lit})

    print("Resolution is : ",tuple(sorted(result)))


def main():
    print("Enter\n1.For modus pollen\n2.For modus tollen\n3.For Resolution")
    choice = int(input("Enter choice : "))

    if choice == 1:
        modus_pollen()

    elif choice == 2:
        modus_tollens()

    elif choice == 3:
        clauses = [(1,-2),(-1,3)]
        print("Clause used : ",clauses)
        resolution(clauses)

    else : print("Invalid Choice")

main()