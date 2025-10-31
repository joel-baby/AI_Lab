import itertools

def calculate_cost(tour,distances):
    
    cost = 0

    for i in range(len(tour)):
        from_city = tour[i]
        to_city = tour[(i+1) % len(tour)]
        cost += distances[(from_city,to_city)]

    return cost

def tsp(city,distances):

    start = city[0]
    other = city[1:]

    best_cost = float('inf')

    for prem in itertools.permutations(other):

        tour = [start] + list(prem)
        cost = calculate_cost(tour,distances)

        if cost < best_cost:
            best_cost = cost
            best_tour = tour

    return best_tour,best_cost

city = []

no_cities = int(input("Enter the number of cities : "))

for i in range(no_cities):
    name = input(f"Enter the name of city {i+1} : ").strip()
    city.append(name)

distances = {}

for i in range(no_cities):
    for j in range(i+1,no_cities):
        val = int(input(f"Enter the distance between {city[i]} and {city[j]} : "))
        distances[(city[i],city[j])] = val
        distances[(city[j],city[i])] = val

best_tour,best_cost = tsp(city,distances)

print(f"Best cost is {best_cost}")
print("Best tour is :")
print(" -> ".join(best_tour) + f"-> {best_tour[0]}")