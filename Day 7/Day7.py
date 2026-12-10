"""
STATUS: Completed

--- Day 7: Lava Flows ---
The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been buried here under the ash and volcanic rock for security reasons.

For additional security reasons (and definitely not just because the Elf responsible for bringing the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. The locations are described in the following ways:

X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)
For example:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
So, in this example, the SHOVEL is at 10185,13797.
"""
from collections import deque
from fractions import Fraction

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
    # Convert known coordinates to exact Fractions
    locations = {k: (Fraction(v[0]), Fraction(v[1])) for k, v in locations.items()}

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

                # Forward: find midpoint when both endpoints are known
                if left in locations and right in locations:
                    x1, y1 = locations[left]
                    x2, y2 = locations[right]

                    # Use exact arithmetic for the midpoint
                    x = (x1 + x2) / 2
                    y = (y1 + y2) / 2

                    locations[name] = (x, y)
                    resolved = True

                # Reverse: find left when midpoint and right are known
                elif name in locations and right in locations:
                    xm, ym = locations[name]
                    x2, y2 = locations[right]

                    locations[left] = (2 * xm - x2, 2 * ym - y2)
                    resolved = True

                # Reverse: find right when midpoint and left are known
                elif name in locations and left in locations:
                    xm, ym = locations[name]
                    x1, y1 = locations[left]

                    locations[right] = (2 * xm - x1, 2 * ym - y1)
                    resolved = True

                else:
                    commands.append(command)

            # Relative offset instruction
            else:
                _, dx, dy, reference = command

                # Forward: find target when reference is known
                if reference in locations:
                    x, y = locations[reference]

                    locations[name] = (x + dx, y + dy)
                    resolved = True

                # Reverse: find reference when target and offset are known
                elif name in locations:
                    x, y = locations[name]

                    locations[reference] = (x - dx, y - dy)
                    resolved = True

                else:
                    commands.append(command)

        # No progress means unresolved or coupled dependencies remain
        if not resolved:
            break

    # Solve remaining coupled equations over exact Fractions
    if commands:
        names = set(locations.keys())
        for command in commands:
            if command[2] == "between":
                names.update((command[0], command[1], command[3]))
            else:
                names.update((command[0], command[3]))

        var_list = sorted(names)
        idx = {var: i for i, var in enumerate(var_list)}
        n = len(var_list)

        rows = []
        for var, (vx, vy) in locations.items():
            row = [Fraction(0)] * (n + 2)
            row[idx[var]] = Fraction(1)
            row[n] = vx
            row[n + 1] = vy
            rows.append(row)

        for command in commands:
            row = [Fraction(0)] * (n + 2)
            if command[2] == "between":
                mid, left, right = command[0], command[1], command[3]
                row[idx[mid]] += Fraction(2)
                row[idx[left]] -= Fraction(1)
                row[idx[right]] -= Fraction(1)
            else:
                target, dx, dy, ref = command
                row[idx[target]] += Fraction(1)
                row[idx[ref]] -= Fraction(1)
                row[n] = Fraction(dx)
                row[n + 1] = Fraction(dy)
            rows.append(row)

        m = len(rows)
        pivots = {}
        r_cur = 0
        for col in range(n):
            pivot_row = None
            for r in range(r_cur, m):
                if rows[r][col] != 0:
                    pivot_row = r
                    break
            if pivot_row is None:
                continue

            rows[r_cur], rows[pivot_row] = rows[pivot_row], rows[r_cur]
            pivot_val = rows[r_cur][col]
            rows[r_cur] = [val / pivot_val for val in rows[r_cur]]

            for r in range(m):
                if r != r_cur and rows[r][col] != 0:
                    factor = rows[r][col]
                    rows[r] = [
                        rows[r][j] - factor * rows[r_cur][j]
                        for j in range(n + 2)
                    ]

            pivots[col] = r_cur
            r_cur += 1
            if r_cur == m:
                break

        for var, col in idx.items():
            if col in pivots:
                r = pivots[col]
                if all(rows[r][c] == 0 or c == col for c in range(n)):
                    locations[var] = (rows[r][n], rows[r][n + 1])

    final_locations = {
        k: (int(round(v[0])), int(round(v[1])))
        for k, v in locations.items()
    }
    return final_locations, commands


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