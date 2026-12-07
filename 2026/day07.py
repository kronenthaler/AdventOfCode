from utils import *
import z3

# f = open('data/day07-sample.txt', 'r')
f = open('data/day07-final.txt', 'r')

lines = [l.strip() for l in f]


# tuple: type, var, [params]
def parse(l):
    matches = re.match(r"(.*) is at (.*),(.*)", l)
    if matches:
        var = matches[1]
        x = int(matches[2])
        y = int(matches[3])
        return 0, var, (x, y)

    matches = re.match(r"(.*) is (.*),(.*) from (.*)", l)
    if matches:
        var = matches[1]
        dx = int(matches[2])
        dy = int(matches[3])
        base = matches[4]
        return 1, var, ((dx, dy), base)

    matches = re.match(r"(.*) is between (.*) and (.*)", l)
    if matches:
        var = matches[1]
        a = matches[2]
        b = matches[3]
        return 2, var, (a, b)

    return None


def part1(lines):
    instr = {}
    for l in lines:
        type, var, params = parse(l)
        instr[var] = (type, params)

    @functools.cache
    def execute(var):
        type, params = instr[var]
        if type == 0:
            return params
        if type == 1:
            (dx, dy), base = params
            return add((dx, dy), execute(base))
        if type == 2:
            a, b = params
            ax, ay = execute(a)
            bx, by = execute(b)
            return (ax + bx) // 2, (ay + by) // 2
        return None

    return execute('SHOVEL')


def part2(lines, target):
    # this works for part 1 as well.
    rules = [parse(l) for l in lines] # there are repeated keys!

    v = {}
    def get_vars(name):
        if name in v:
            return v[name]
        x = z3.Real(name+'_x')
        y = z3.Real(name+'_y')
        v[name] = x,y
        return x,y

    s = z3.Solver()

    for r in rules:
        op, loc, ps = r
        if op == 0:
            x, y = ps
            lx, ly = get_vars(loc)
            s.add(lx == x, ly == y)
            continue
        if op == 1:
            (dx, dy), loc2 = ps
            (lx, ly), (lx2, ly2) = get_vars(loc), get_vars(loc2)
            s.add(lx == lx2 + dx, ly == ly2 + dy)
            continue
        if op == 2:
            loc1, loc2 = ps
            (lx, ly), (lx1, ly1), (lx2, ly2) = get_vars(loc), get_vars(loc1), get_vars(loc2)
            s.add(lx - lx1 == lx2 - lx, ly - ly1 == ly2 - ly)
            continue

    assert(z3.sat == s.check())

    x, y = get_vars(target)
    x = s.model()[x].as_long()
    y = s.model()[y].as_long()

    return (x, y)


print("part1: ", part1(lines))
print("part1: ", part2(lines, 'SHOVEL'))
print("part2: ", part2(lines, 'X'))
