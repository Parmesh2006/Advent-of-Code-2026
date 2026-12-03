"""
STATUS: COMPLETED

--- Day 2: Fulminating Farmland ---
You ride the train to its first stop: a large farm surrounded by fields. The Elves explain that you're not actually here for anything the farm grows; 
apparently, this farm also collects thunder from passing storms. This explains the surprisingly rumbly crates being loaded onto the train.

In an attempt to distance yourself from the noise, you take a walk and explore some of the farm. After a few minutes, you come across some Elves tinkering 
with an interesting-looking robot.

From a brief conversation, you learn that the robot's job is to follow a long series of colorful waypoints, automatically watering, fertilizing, and weeding 
as it travels. The Elves are trying to figure out how far the robot's current program will take it.

The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. 
So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the 
indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), 
while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.

For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint
After these instructions, the robot has traveled a total distance of 16.

Here are a few more examples:

A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.
"""

# one line input of instructions
with open("input.txt") as file:
    program = [char for char in str(file.read()).replace("\n", "")]

# PART 1: Always traverse to the right, and go to NEXT waypoint
traverseWorld = "roygbv"

def traverse(instruction):
    part1_steps = 0
    currentIndex = 0

    """
    if traverseWorld[currentIndex] == program[i]:
        part1_steps+6 automatically to steps (next waypoint)
        current stays the same
    else:
        forward steps = (index of new - current index) % 6
        current index = (current index + forward steps) % 6

        part1_steps + forward stepss
    """
    for i in instruction:
        if traverseWorld[currentIndex] == i:
            part1_steps += 6
        else:
            # calculate distance
            distance = (traverseWorld.index(i) - currentIndex) % 6

            # add the distance to the steps
            part1_steps += distance

            # move to next index using the distance
            currentIndex = (currentIndex + distance) % 6

    return part1_steps

"""
PART 2: Arrange the moves in a way the robot always moves the furthest
    - Instructions must be arranged in a way that the furthest moves are done first

For "roygbvroygbvroygbv...", if the initial program was "rybryb":
    - 'r' - distance 6, 'y' - distance 2, 'b' - distance 4 => choose 'r'
    - choose 'r' again
    - between 'y' and 'b', 'b' has higher distance => choose 'b'
    - choose 'b' again
    - choose 'y' twice

REARRANGED: rrbbyy
"""
def rearrange(instruction):
    rearrangedInstructions = []
    currentIndex = 0

    while instruction != []:
        maxDist = -1
        maxDistIndex = -1

        for i in range(0, len(instruction)):
            # calculate distance
            distance = (traverseWorld.index(instruction[i]) - currentIndex) % 6

            # if distance is 0, must travel 6
            distance = 6 if distance == 0 else distance

            # check if distance greater than maxDist
            if distance > maxDist:
                maxDist = distance
                maxDistIndex = i

        # move to selected color
        currentIndex = traverseWorld.index(instruction[maxDistIndex])

        rearrangedInstructions.append(instruction[maxDistIndex])
        instruction.pop(maxDistIndex)

    return rearrangedInstructions

# OUTPUT
print(f"PART 1: {traverse(program.copy())}")
print(f"PART 2: {traverse(rearrange(program.copy()))}")