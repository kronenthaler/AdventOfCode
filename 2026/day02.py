from utils import *

# f = open('data/day02-sample.txt', 'r')
f = open('data/day02-final.txt', 'r')

lines = [l.strip() for l in f]

looukp = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def part1(l, pos):
    total = 0
    for c in l:
        next_pos = looukp[c]
        if pos == next_pos:
            total += len(looukp)
        elif pos < next_pos:
            total += next_pos - pos
        else:
            total += (len(looukp)-pos) + next_pos
        pos = next_pos

    return total


def part2(l):
    return part1("".join(sorted(list(l), key=lambda x: looukp[x], reverse=True)), 0)


for l in lines:
    print("part1: ", part1(l, 0))
    print("part2: ", part2(l))
