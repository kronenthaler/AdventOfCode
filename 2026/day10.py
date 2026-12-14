import copy
from copy import deepcopy

from utils import *
import math

f = open('data/day10-sample.txt', 'r')
# f = open('data/day10-final.txt', 'r')

lines = [l.strip() for l in f]

regions = []
region = []
for line in lines:
    if len(line) == 0:
        regions.append(region)
        region = []
        continue
    else:
        region.append(list(line))
regions.append(region)


def print_region(region):
    print("\n".join(["".join(row) for row in region]))
    print("="* len(region[0]))


def start_positions(region):
    robots = [(i, j) for i in range(len(region)) for j in range(len(region[i])) if region[i][j] == "@"]

    for (i, j) in robots:
        region[i][j] = "."

    shelters = []
    for robot in robots:
        q = [robot]
        visited = set()
        while len(q) > 0:
            (i, j) = q.pop(0)
            if region[i][j] == "S":
                shelters.append((i, j))
                break
            for (di, dj), dir in Steps2DWithDirection:
                if 0 <= i + di < len(region) and 0 <= j + dj < len(region[0]) and region[i + di][j + dj] in '.S' and (
                        i + di, j + dj) not in visited:
                    q.append((i + di, j + dj))
                    visited.add((i + di, j + dj))

    return robots, shelters

def part1(regions):
    def solve_region(region):
        robots, _ = start_positions(region)

        solutions = []
        visited = set((i, j) for i, j in robots)
        queue = list([((i, j), "") for i, j in robots])
        while len(queue) > 0:
            (i, j), path = queue.pop(0)
            if region[i][j] == "S":
                solutions.append(path)
                continue

            for (di, dj), dir in Steps2DWithDirection:
                if 0 <= i + di < len(region) and 0 <= j + dj < len(region[0]) and region[i + di][j + dj] in '.S' and (
                        i + di, j + dj) not in visited:
                    queue.append(((i + di, j + dj), path + dir))
                    visited.add((i + di, j + dj))
        # print(sum(len(s) for s in solutions), solutions)
        return sum(len(s) for s in solutions)

    return math.prod(solve_region(region) for region in regions)


def part2(regions):
    def is_solution(robots, region):
        for (i, j) in robots:
            if region[i][j] != 'S':
                return False
        return True

    def H(robots, shelters):
        return max(abs(i-di) + abs(j+dj) for (i,j), (di,dj) in zip(robots, shelters))

    def is_valid(i, j, region):
        return 0 <= i < len(region) and 0 <= j < len(region[0]) and region[i][j] in '.S'

    def solve_region(region):
        robots, shelters = start_positions(region)

        visited = {}

        queue = PriorityQueue()
        queue.put((H(robots, shelters), tuple(robots), ""))
        while not queue.empty():
            dist, robots, path = queue.get()

            if is_solution(robots, region):
                # print('solution region', len(path), path)
                return len(path)

            for (di, dj), dir in Steps2DWithDirection:
                new_state = tuple([(i + di, j + dj) if is_valid(i+di, j+dj, region) else (i,j) for (i, j) in robots])
                new_distance = len(path) + 1 + H(new_state, shelters)
                if new_state not in visited or visited[new_state] > len(path) + 1:
                    visited[new_state] = len(path) + 1
                    queue.put((new_distance, new_state, path + dir))

        return -666

    return math.prod(solve_region(region) for region in regions)


print("part1: ", part1(copy.deepcopy(regions)))
print("part2: ", part2(copy.deepcopy(regions)))
