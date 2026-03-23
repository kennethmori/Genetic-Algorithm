import math
import random


DEFAULT_LOCATIONS = {
    "USM Main Gate": (0, 0),
    "USM Library": (2, 5),
    "USM Administration Building": (5, 5),
    "USM Science Laboratory": (6, 2),
    "USM College of Engineering and Information Technology": (4, 3),
    "USM Student Center": (3, 1),
}

POPULATION_SIZE = 20
GENERATIONS = 80
MUTATION_RATE = 0.15


def distance(location_a, location_b, location_coordinates):
    ax, ay = location_coordinates[location_a]
    bx, by = location_coordinates[location_b]
    return math.hypot(ax - bx, ay - by)


def route_distance(route, location_coordinates):
    total = 0
    for index in range(len(route)):
        current_location = route[index]
        next_location = route[(index + 1) % len(route)]
        total += distance(current_location, next_location, location_coordinates)
    return total


def create_route(location_names):
    route = location_names[:]
    random.shuffle(route)
    return route


def create_population(location_names):
    return [create_route(location_names) for _ in range(POPULATION_SIZE)]


def select_parents(population, location_coordinates):
    ranked = sorted(population, key=lambda route: route_distance(route, location_coordinates))
    return ranked[: POPULATION_SIZE // 2]


def crossover(parent_a, parent_b):
    start = random.randint(0, len(parent_a) - 2)
    end = random.randint(start + 1, len(parent_a) - 1)
    child = [None] * len(parent_a)
    child[start : end + 1] = parent_a[start : end + 1]

    parent_b_items = [location for location in parent_b if location not in child]
    fill_index = 0

    for index, location in enumerate(child):
        if location is None:
            child[index] = parent_b_items[fill_index]
            fill_index += 1

    return child


def mutate(route):
    route = route[:]
    if random.random() < MUTATION_RATE:
        first = random.randint(0, len(route) - 1)
        second = random.randint(0, len(route) - 1)
        route[first], route[second] = route[second], route[first]
    return route


def evolve(population, location_coordinates):
    parents = select_parents(population, location_coordinates)
    next_generation = parents[:]

    while len(next_generation) < POPULATION_SIZE:
        parent_a, parent_b = random.sample(parents, 2)
        child = crossover(parent_a, parent_b)
        next_generation.append(mutate(child))

    return next_generation


def get_user_locations():
    print("Campus Route Optimization Demo")
    print("Press Enter to use the default USM buildings and departments.")
    raw_count = input("Number of buildings or departments to enter (minimum 3): ").strip()

    if not raw_count:
        print("Using default USM buildings and departments.\n")
        return DEFAULT_LOCATIONS

    try:
        count = int(raw_count)
    except ValueError:
        print("Invalid number. Using default USM buildings and departments.\n")
        return DEFAULT_LOCATIONS

    if count < 3:
        print("At least 3 buildings or departments are needed. Using default USM buildings and departments.\n")
        return DEFAULT_LOCATIONS

    custom_locations = {}
    print("Enter each building or department name and coordinates.")
    print("Example coordinates: x=2 y=5\n")

    for index in range(1, count + 1):
        name = input(f"Building or department {index} name: ").strip()
        if not name:
            name = f"Location {index}"

        x_value = float(input(f"{name} x-coordinate: ").strip())
        y_value = float(input(f"{name} y-coordinate: ").strip())
        custom_locations[name] = (x_value, y_value)

    print()
    return custom_locations


def main():
    random.seed(7)
    location_coordinates = get_user_locations()
    location_names = list(location_coordinates.keys())
    population = create_population(location_names)

    for _ in range(GENERATIONS):
        population = evolve(population, location_coordinates)

    best_route = min(population, key=lambda route: route_distance(route, location_coordinates))
    best_distance = route_distance(best_route, location_coordinates)

    print("Best route found for visiting campus buildings and departments:")
    print(" -> ".join(best_route + [best_route[0]]))
    print(f"Total distance: {best_distance:.2f}")


if __name__ == "__main__":
    main()
