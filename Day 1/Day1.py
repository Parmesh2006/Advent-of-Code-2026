"""
STATUS: COMPLETED

--- Day 1: Dusty Shed ---
"So, you know how we've been having such bad weather?" The Elf's hat is almost blown off 
her head as she leads you further into the outskirts of the North Pole complex. 
"The planes haven't been able to fly for a while, which means we're getting quite low on supplies. 
If we don't get new parts soon, we won't have time to make all the presents for Christmas!"

She leads you around a corner and toward a building you've never been inside. "Of course, we 
haven't always used planes." You almost trip over a long piece of metal as she slowly pushes 
open a rusty door on the side of the building. It takes your vision a few moments to adjust 
to the darkness; at first, all you can make out is dust and cobwebs.

"That brings us to our backup plan." You finally manage to resolve the large machine in the 
middle of the room: it's a giant Christmas train! Elves are hurriedly cleaning, organizing, 
loading, and otherwise preparing the train for immediate departure.

The Elf carefully leads you through the chaos. "There's an old rail network that reaches enough 
of the important facilities near here to get us what we need, if you're quick." Clearly, the Elves 
have already decided that you will be going on this mission.

To save Christmas, the Elves need you to return with the supplies they need by December 12th.

Collect stars by solving puzzles. Two puzzles will be made available on each day; the second 
puzzle is unlocked when you complete the first. Each puzzle grants one star. Good luck!

There are only six more types of things that the Elves need to find and load on the train 
before it can depart. All of the crates, tanks, boxes, and bins are labeled with the ID number of 
the type of thing they contain; the Elves have even found a list of each container's ID number 
(your puzzle input) for you to reference.

Unfortunately, although there was clearly a careful inventory management system at work here once, 
those records seem to have been lost, and so nobody remembers what each ID actually means.

You approach a group of Elves searching for the contraptions, gizmos, and apparatuses. They have 
had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they 
used to have a lot of apparatuses and gizmos and contraptions.
"""
import math

# Open the file first and get all data
data = []

with open("input.txt") as file:
    for line in file:
        if "\n" in line:
            data.append(int(line.replace("\n", "")))
        else:
            data.append(int(line))

# Identify three most common IDs in the list
itemCounts = dict()

for i in data:
    if str(i) not in itemCounts.keys():
        itemCounts[str(i)] = 1
    else:
        itemCounts[str(i)] += 1

# Sort by values in descending order
sortedCounts = dict(sorted(itemCounts.items(), key=lambda item:item[1], reverse=True))
keys = [int(i) for i in list(sortedCounts.keys())]

# PART 1: first three elements of the sortedCounts dict are the most common - PRODUCT of all
part1 = math.prod(keys[0:3])

# PART 2: last three elements of the sortedCounts dict are the least common - PRODUCT of all
part2 = math.prod(keys[-3:])

# OUTPUT
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")