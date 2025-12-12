from utils import *

# f = open('data/day12-sample.txt', 'r')
f = open('data/day12-final.txt', 'r')

pieces = []
queries = []
lines = [l.strip() for l in f]
i = 0
while i < len(lines):
    if len(pieces) < 6:
        i += 1 # index
        p = "".join([lines[i], lines[i+1], lines[i+2]])
        pieces.append(p)
        i += 4 # empty line
        continue
    else:
        size = tuple(map(int, lines[i].split(':')[0].split('x')))
        gifts = list(map(int, [l.strip() for l in lines[i].split(':')[1].strip().split(' ')]))
        queries.append((size, gifts))
        i += 1


def part1(l):
    count = 0
    for (w, l), gifts in queries:
        total_area = w * l
        required_area = sum(g * pieces[i].count('#') for i, g in enumerate(gifts))

        if total_area < required_area: # don't bother it won't fit
            continue

        maxx = w // 3
        maxy = l // 3
        if maxx * maxy >= sum(gifts): # can they be simply tiled?
            count += 1
        else:
            print('trolled')

    return count


def part2(l):
    pass


print("part1: ", part1(lines))
print("part2: ", part2(lines))
