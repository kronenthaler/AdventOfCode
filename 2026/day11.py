from utils import *

# f = open('data/day11-sample.txt', 'r')
f = open('data/day11-final.txt', 'r')

lines = [l.strip() for l in f]


def add(x):
    return lambda acc: acc + x


def sub(x):
    return lambda acc: x - acc


def addIf(x, y, f):
    return lambda acc: acc + x if f(acc, y) else acc


def subIf(x, y, f):
    return lambda acc: x - acc if f(acc, y) else acc

def gt(x,y):
    return x > y

def lt(x,y):
    return x < y


instructions = [] # lambdas
for l in lines:
    print(l)
    # parse and create the closure for each instruction
    matches = re.match(r'acc = acc \+ ([+-]?[0-9]+)( if acc ([<>]) ([+-]?[0-9]*))?', l)
    if matches:
        if matches[2] is not None:
            instructions.append(addIf(int(matches[1]), int(matches[4]), gt if matches[3] == '>' else lt))
        else:
            instructions.append(add(int(matches[1])))
        continue
    matches = re.match(r'acc = ([+-]?[0-9]+) - acc( if acc ([<>]) ([+-]?[0-9]*))?', l)
    if matches:
        if matches[2] is not None:
            instructions.append(subIf(int(matches[1]), int(matches[4]), gt if matches[3] == '>' else lt,))
        else:
            instructions.append(sub(int(matches[1])))


def part1(instructions):
    acc = 2026
    for inst in instructions:
        acc = inst(acc)

    return acc


def part2(l):
    # find the inputs that generate 2026 as output for any unconstrained integer input.
    pass


print("part1: ", part1(instructions))
print("part2: ", part2(lines))
