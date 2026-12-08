import functools
import math

from utils import *

# f = open('data/day08-sample.txt', 'r')
f = open('data/day08-final.txt', 'r')

lines = [l.strip() for l in f]
seed = re.search(r'Seed: (.*)', lines[0])[1]
start = int(re.search(r'Password start: (.*)', lines[1])[1])
length = int(re.search(r'Password length: (.*)', lines[2])[1])


def part1():
    step = 1
    target = seed
    while len(target) < start + length:
        # print(step-1, target)
        chunk = target[step-1:(step-1)+step]
        target += chunk[::-1]
        step += 1
    return target[start-1:(start-1)+length]


def part2(offset):
    def gauss(n):
        return (n * (n + 1)) // 2

    # gets character at index (from 1) i
    @functools.cache
    def find(i):
        if i <= len(seed):
            return seed[i - 1]
        N = math.ceil((-1 + math.sqrt(1-8*(len(seed)-i))) / 2)
        return find(2 * N + len(seed) + gauss(N - 1) - i)  # holy formula

    solution = ""
    for i in range(length):
        solution += find(start + offset + i)
    return solution

print("part1: ", part1())
print("part2: ", part2(0))
print("part2: ", part2(10 ** 14)) # 31202123
# scjjqnhmqsjbhmqs