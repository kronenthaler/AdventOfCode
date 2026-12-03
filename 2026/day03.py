from utils import *

# f = open('data/day03-sample.txt', 'r')
f = open('data/day03-final.txt', 'r')

lines = [l.strip() for l in f]
pos = []
for i in range(0, len(lines)):
    for j in range(0, len(lines[i])):
        if lines[i][j] == '#':
            pos.append((i, j))

def part1(l, must_align=True):
    squares = set()
    for a in range(0, len(pos)):
        for b in range(a + 1, len(pos)):
            i, j = pos[a]
            i1, j1 = pos[b]

            dx = abs(i - i1)
            dy = abs(j - j1)

            if must_align and dy != 0: continue

            incs = [(0, 0), (dx, dy), (dx + dy, dy - dx), (dy, -dx)]

            points = list()
            for di, dj in incs:
                if 0 <= i + di < len(l) and 0 <= j + dj < len(l[i]) and l[i+di][j+dj] == '#':
                    points.append((i+di, j+dj))

            if len(points) == 4:
                # if the distance between each point is the same?
                solution = sorted(points).__str__()
                squares.add(solution)

    return len(squares)


print("part1: ", part1(lines))
print("part2: ", part1(lines, False))
