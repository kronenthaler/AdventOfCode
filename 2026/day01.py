from collections import Counter

from utils import *

# f = open('data/day01-sample.txt', 'r')
f = open('data/day01-final.txt', 'r')

lines = [int(l.strip()) for l in f]


def part1(l, top=True):
    top3 = [n for n, c in sorted(Counter(l).most_common(), key=lambda x: x[1], reverse=top)[0:3]]
    total = 1
    for n in top3:
        total *= n
    return total


print("part1: ", part1(lines, True))
print("part2: ", part1(lines, False))
