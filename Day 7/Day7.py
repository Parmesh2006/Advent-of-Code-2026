
from collections import deque

# Read input
with open("input.txt") as file:
    lines = [line.strip() for line in file if line.strip()]


def parse_input(lines):
    locations = {}
    commands = deque()

    for line in lines:
        if " is at " in line:
            name, coordinates = line.split(" is at ")
            x, y = map(int, coordinates.split(","))

            locations[name] = (x, y)

        elif " is between " in line:
            name, references = line.split(" is between ")
            left, right = references.split(" and ")

            commands.append((name, left, "between", right))

        else:
            name, instruction = line.split(" is ")
            offset, reference = instruction.split(" from ")

            dx, dy = map(int, offset.split(","))

            commands.append((name, dx, dy, reference))

    return locations, commands


def resolve_all(commands, locations):
    commands = deque(commands)

    while commands:
        resolved = False

        # Process only the commands currently in the queue
        for _ in range(len(commands)):
            command = commands.popleft()

            name = command[0]

            # Midpoint instruction
            if command[2] == "between":
                left = command[1]
                right = command[3]

                if left in locations and right in locations:
                    x1, y1 = locations[left]
                    x2, y2 = locations[right]

                    # Use exact arithmetic for the midpoint
                    x = (x1 + x2) / 2
                    y = (y1 + y2) / 2

                    locations[name] = (x, y)
                    resolved = True

                else:
                    commands.append(command)

            # Relative offset instruction
            else:
                _, dx, dy, reference = command

                if reference in locations:
                    x, y = locations[reference]

                    locations[name] = (x + dx, y + dy)
                    resolved = True

                else:
                    commands.append(command)

        # No progress means unresolved dependencies remain
        if not resolved:
            break

    return locations, commands


# Parse input
locations, commands = parse_input(lines)

# Part 1
locationsPart1, remainingPart1 = resolve_all(
    commands,
    locations.copy()
)

if "SHOVEL" in locationsPart1:
    print(f"PART 1: {locationsPart1['SHOVEL']}")
else:
    print("PART 1: SHOVEL could not be resolved.")

# Part 2
locationsPart2, remainingPart2 = resolve_all(
    commands,
    locations.copy()
)

if "X" in locationsPart2:
    print(f"PART 2: {locationsPart2['X']}")
else:
    print("PART 2: X could not be resolved.")

"""
# Diagnostics
print("\n--- DIAGNOSTICS ---")
print("Initial locations:", len(locations))
print("Total commands:", len(commands))
print("Part 1 unresolved commands:", len(remainingPart1))
print("Part 2 unresolved commands:", len(remainingPart2))

if remainingPart2:
    print("\nUnresolved commands:")
    for command in remainingPart2:
        print(command)
"""