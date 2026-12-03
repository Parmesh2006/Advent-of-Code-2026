"""
STATUS: COMPLETED

--- Day 3: Foggy Forest ---
The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. 
The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in 
predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four 
trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?
"""
from itertools import combinations

with open("input.txt") as file:
    foggyForest = [[j for j in line.replace("\n", "")] for line in file]

#for i in foggyForest:
#    print(i)

"""
PART 1: Regular Squares
"""
# Iterate through every possible square size (i x i) -> 2x2 to NxN -> N being length(foggyForest)
# vertical coordinates: 0 to N-i right-exclusive
# horizontal coordinates: 0 to N-i right-exclusive
N = len(foggyForest)
numSquares = 0

for i in range(1, N):
    for vert in range(0, N - i):
        for horz in range(0, N - i):
            checkIfAllHash = [
                foggyForest[vert][horz],
                foggyForest[vert + i][horz],
                foggyForest[vert][horz + i],
                foggyForest[vert + i][horz + i]
            ]

            # check if all trees, and increment squares
            if all(x == "#" for x in checkIfAllHash):
                numSquares += 1

"""
PART 2: Diagonal Squares + Regular Squares - FULL APPROACH

Count squares in any rotation, only branch downwards

ALGORITHM:
    1. Collect the coordinates of every tree (#)
    2. Select every possible pair of trees. Treat that pair as the endpoints of a potential diagonal.
    3. Calculate the midpoint of that diagonal.
    4. Rotate the diagonal vector by 90 degrees to obtain the other diagonal.
    5. Calculate the two remaining corner coordinates.
    6. Check whether both coordinates contain trees and are within grid bounds.
"""
coordinatesOfAllTrees = []

for i in range(0, N):
    for j in range(0, N):
        if foggyForest[i][j] == "#":
            coordinatesOfAllTrees.append((i, j))

treeSet = set(coordinatesOfAllTrees)

# store the unique squares to the set
squaresAll = set()

for A, C in combinations(treeSet, 2):
    # calculate midpoint
    midpoint = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)

    # calculate diagonal vector and rotate 90 degrees and half it
    diagVec = (C[0] - A[0], C[1] - A[1])
    rotHalf = (-diagVec[1] / 2, diagVec[0] / 2)

    # calculate remaining corners
    B = (midpoint[0] + rotHalf[0], midpoint[1] + rotHalf[1])
    D = (midpoint[0] - rotHalf[0], midpoint[1] - rotHalf[1])

    # check bounds
    if not (B[0] < N and B[1] < N and D[0] < N and D[1] < N):
        continue

    # check whether both positions contain trees
    if B in treeSet and D in treeSet:
        # add unique square to the set
        square = tuple(sorted([A, B, C, D]))

        squaresAll.add(square)


# OUTPUT
print(f"PART 1: {numSquares}")
print(f"PART 2: {len(squaresAll)}")