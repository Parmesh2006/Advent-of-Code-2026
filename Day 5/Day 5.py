"""
STATUS: COMPLETED

--- Day 5: Rhythmic Factory ---
You leave the mountains of shipping containers and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]
Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
The sum of all of these numbers (counting each distinct number only once) is 4268.
"""

from itertools import product, chain
from collections import deque

# open and read file, and add all to list
with open("input.txt") as file:
    line = [lin for lin in file][0]

    diffOpersForPerm = [oper for oper in line.replace("[", "").replace("]", "").split(" ")]

"""
PART A:

[A] - appends A
[*A] - multiplies A
[/A] - divides by A
[A->B] - all instances of A are replaced by B
[oct] - swaps representation of decimal to octal
[bksp] - deletes rightmost number; if val == 0, it stays 0

REQUIREMENTS:
    | Can choose the same one multiple times
    | Have at most 3 operations chosen to obtain value
"""
# execute tuple operation
def executeOperation(operation: tuple):
    currentNum = 0

    for i in operation:
        if i == "bksp":
            if len(str(currentNum)) > 1:
                currentNum = int(str(currentNum)[:-1])
            else:
                currentNum = 0
        elif i == "oct":
            currentNum = int(str(oct(currentNum)).replace("0o", ""))
        elif "->" in i:
            replacers = i.split("->")
            tempNum = [i for i in str(currentNum)]

            for j in range(0, len(tempNum)):
                if tempNum[j] == replacers[0]:
                    tempNum[j] = replacers[1]

            currentNum = int("".join(tempNum))
        elif i[0] == "/":
            # Floor division
            currentNum //= int(i[1:])
        elif i[0] == "*":
            currentNum *= int(i[1:])
        else:
            # append the number
            currentNum = int(str(currentNum) + i)

    return currentNum

# Generate all permutations with repetition for lengths 1, 2, and 3
all_perms = [()] + list(
    chain.from_iterable(product(diffOpersForPerm, repeat=r) for r in range(1, 4))
)

setOfDistinctAns = set()

for perm in all_perms:
    setOfDistinctAns.add(executeOperation(perm))

"""
PART B:

Sometimes, when their code is compiling, the Elves have time for more than three button presses. 
They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. 
In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would 
cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 
would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. 
The sum of every distinct number you could obtain is 35332647.
"""
# USE BFS, and keep set of seen to not repeat over same nodes
def applySingleOperation(start, oper):
    end = start

    if oper == "bksp":
        if len(str(end)) > 1:
            end = int(str(end)[:-1])
        else:
            end = 0
    elif oper == "oct":
        end = int(str(oct(end)).replace("0o", ""))
    elif "->" in oper:
        replacers = oper.split("->")
        tempNum = [i for i in str(end)]
    
        for i in range(0, len(tempNum)):
            if tempNum[i] == replacers[0]:
                tempNum[i] = replacers[1]
    
        end = int("".join(tempNum))
    elif oper[0] == "/":
        # Floor division
        end //= int(oper[1:])
    elif oper[0] == "*":
        end *= int(oper[1:])
    else:
        # append the number
        end = int(str(end) + oper)

    # only return end if its less than 10000
    return end if end <= 9999 else start
    
# use deque and visited set to keep track of nodes
queue = deque([0]) # keeps track of what to explore next
visited = {0} # every distinct number discovered

while queue:
    currentNum = queue.popleft()

    # for every operation apply and add to currentNum and queue, if they aren't there
    for oper in diffOpersForPerm:
        out = applySingleOperation(currentNum, oper)

        if out not in visited:
            queue.append(out)
            visited.add(out)

# OUTPUT
print(f"PART 1: {sum(setOfDistinctAns)}")
print(f"PART 2: {sum(visited)}")