import random


DEFAULT_EXAMS = [
    "Programming Fundamentals",
    "Discrete Mathematics",
    "English Communication",
    "Database Systems",
    "Physics",
]

DEFAULT_TIMESLOTS = [
    "Mon 8:00 AM",
    "Mon 1:00 PM",
    "Tue 8:00 AM",
    "Tue 1:00 PM",
    "Wed 8:00 AM",
]

DEFAULT_ROOMS = [
    "USM Room A",
    "USM Room B",
]

DEFAULT_STUDENT_GROUPS = {
    "BSCS 2A": [
        "Programming Fundamentals",
        "Discrete Mathematics",
        "English Communication",
        "Database Systems",
    ],
    "BSIT 2A": [
        "Discrete Mathematics",
        "English Communication",
        "Physics",
    ],
    "BSIS 2A": [
        "English Communication",
        "Database Systems",
        "Physics",
    ],
}

POPULATION_SIZE = 30
GENERATIONS = 100
MUTATION_RATE = 0.2


def create_schedule(exams, timeslots, rooms):
    return {
        exam: (random.choice(timeslots), random.choice(rooms))
        for exam in exams
    }


def create_population(exams, timeslots, rooms):
    return [create_schedule(exams, timeslots, rooms) for _ in range(POPULATION_SIZE)]


def schedule_penalty(schedule, student_groups):
    penalty = 0

    exam_items = list(schedule.items())
    for index, (_, assignment_a) in enumerate(exam_items):
        slot_a, room_a = assignment_a
        for _, assignment_b in exam_items[index + 1 :]:
            slot_b, room_b = assignment_b
            if slot_a == slot_b and room_a == room_b:
                penalty += 50

    for exams in student_groups.values():
        used_slots = {}
        for exam in exams:
            if exam not in schedule:
                continue
            slot, _ = schedule[exam]
            used_slots[slot] = used_slots.get(slot, 0) + 1
        for count in used_slots.values():
            if count > 1:
                penalty += 40 * (count - 1)

    return penalty


def select_parents(population, student_groups):
    ranked = sorted(population, key=lambda schedule: schedule_penalty(schedule, student_groups))
    return ranked[: POPULATION_SIZE // 2]


def crossover(parent_a, parent_b, exams):
    child = {}
    for exam in exams:
        child[exam] = random.choice([parent_a[exam], parent_b[exam]])
    return child


def mutate(schedule, exams, timeslots, rooms):
    updated = dict(schedule)
    if random.random() < MUTATION_RATE:
        exam = random.choice(exams)
        updated[exam] = (random.choice(timeslots), random.choice(rooms))
    return updated


def evolve(population, exams, timeslots, rooms, student_groups):
    parents = select_parents(population, student_groups)
    next_generation = parents[:]

    while len(next_generation) < POPULATION_SIZE:
        parent_a, parent_b = random.sample(parents, 2)
        child = crossover(parent_a, parent_b, exams)
        next_generation.append(mutate(child, exams, timeslots, rooms))

    return next_generation


def parse_csv_input(prompt, default_values):
    raw_value = input(prompt).strip()
    if not raw_value:
        return default_values

    items = [item.strip() for item in raw_value.split(",") if item.strip()]
    return items or default_values


def parse_student_groups(exams):
    print("Press Enter to use the default USM student groups.")
    raw_count = input("Number of student groups to enter: ").strip()

    if not raw_count:
        print("Using default USM student groups.\n")
        return DEFAULT_STUDENT_GROUPS

    try:
        count = int(raw_count)
    except ValueError:
        print("Invalid number. Using default USM student groups.\n")
        return DEFAULT_STUDENT_GROUPS

    custom_groups = {}
    print("Enter the exams taken by each group, separated by commas.")
    print(f"Available exams: {', '.join(exams)}\n")

    for index in range(1, count + 1):
        group_name = input(f"Group {index} name: ").strip()
        if not group_name:
            group_name = f"Group {index}"

        raw_exams = input(f"Exams for {group_name}: ").strip()
        selected_exams = [exam.strip() for exam in raw_exams.split(",") if exam.strip() in exams]

        if not selected_exams:
            selected_exams = exams[:]

        custom_groups[group_name] = selected_exams

    print()
    return custom_groups


def get_user_schedule_data():
    print("Exam Schedule Optimization Demo")
    print("Press Enter on any line to use the default USM data.\n")

    exams = parse_csv_input(
        "Enter exam subjects separated by commas: ",
        DEFAULT_EXAMS,
    )
    timeslots = parse_csv_input(
        "Enter time slots separated by commas: ",
        DEFAULT_TIMESLOTS,
    )
    rooms = parse_csv_input(
        "Enter rooms separated by commas: ",
        DEFAULT_ROOMS,
    )
    student_groups = parse_student_groups(exams)

    return exams, timeslots, rooms, student_groups


def main():
    random.seed(11)
    exams, timeslots, rooms, student_groups = get_user_schedule_data()
    population = create_population(exams, timeslots, rooms)

    for _ in range(GENERATIONS):
        population = evolve(population, exams, timeslots, rooms, student_groups)

    best_schedule = min(population, key=lambda schedule: schedule_penalty(schedule, student_groups))

    print("Best exam schedule found:")
    for exam in exams:
        slot, room = best_schedule[exam]
        print(f"{exam}: {slot} - {room}")

    print(f"Penalty score: {schedule_penalty(best_schedule, student_groups)}")


if __name__ == "__main__":
    main()
