from utils import *

# f = open('data/day05-sample.txt', 'r')
f = open('data/day05-final.txt', 'r')

lines = [l.strip() for l in f]

commands = [] # lambdas

def change(a, b):
    return lambda x: int(str(x).replace(a, b))


def divide(b):
    return lambda x: x // b


def mulitply(b):
    return lambda x: x * b


def constant(a):
    return lambda x: a if x == 0 else (x * 10) + a


for l in lines:
    for cmd in l.split(' '):
        match = re.match(r'\[(.*)\]', cmd)[1]
        if match == 'bksp':
            commands.append(lambda x: 0 if x < 10 else x // 10)
        elif match == 'oct':
            commands.append(lambda x: int(oct(x)[2:]))
        elif (ab := re.match(r'(\d+)->(\d+)', match)):
            commands.append(change(ab[1], ab[2]))
        elif (a := re.match(r'\*(\d+)', match)):
            commands.append(mulitply(int(a[1])))
        elif (a := re.match(r'/(\d+)', match)):
            commands.append(divide(int(a[1])))
        else:
            commands.append(constant(int(match)))


def part1(limit):
    visited = dict()
    visited[0] = []
    queue = PriorityQueue()
    queue.put((0, []))
    while not queue.empty():
        value, seq = queue.get()

        for i, cmd in enumerate(commands):
            new_value = cmd(value)
            if limit(new_value, seq) and (new_value not in visited or len(visited[new_value]) > len(seq) + 1):
                visited[new_value] = seq + [i]
                queue.put((new_value, seq + [i]))

    return sum(visited)


print("part1: ", part1(lambda _, s: len(s) < 3))
print("part2: ", part1(lambda v, _: len(str(v)) < 5))
